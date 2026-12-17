#!/usr/bin/env python3
"""Controles locales de Odiseo. Python 3.9+, sin dependencias externas."""
import argparse
import contextlib
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from portable_lock import file_lock

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / "odiseo.settings.json"
STAGE_STATES = {"pending", "in_progress", "in_review", "rejected", "approved", "outdated", "failed"}
EXECUTION_STATES = {"pending", "planning", "plan_review", "implementing", "testing", "in_review", "changes_requested", "approved", "outdated", "failed"}
STAGE_TRANSITIONS = {
    "pending": {"in_progress"}, "in_progress": {"in_review", "failed"},
    "in_review": {"in_progress", "failed"}, "rejected": {"in_progress"},
    "outdated": {"in_progress"}, "failed": {"in_progress"}, "approved": set(),
}
EXECUTION_TRANSITIONS = {
    "pending": {"planning"}, "planning": {"plan_review", "failed"},
    "plan_review": {"planning", "failed"}, "implementing": {"testing", "failed"},
    "testing": {"in_review", "changes_requested", "failed"},
    "in_review": {"changes_requested", "failed"},
    "changes_requested": {"implementing", "planning"},
    "outdated": {"planning"}, "failed": {"planning"}, "approved": set(),
}
IGNORED = {".git", "node_modules", "__pycache__", ".next", "dist", "build", "coverage", ".venv",
           "test-results", "playwright-report", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".cache", ".coverage"}


class WorkflowError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise WorkflowError(message)


def project_path(value):
    require(isinstance(value, str) and value.strip(), "Ruta vacía o inválida.")
    relative = Path(value)
    require(not relative.is_absolute() and ".." not in relative.parts, "La ruta debe estar dentro del proyecto: " + value)
    path = ROOT / relative
    require(path.resolve().is_relative_to(ROOT.resolve()), "Ruta fuera del proyecto: " + value)
    return path


def digest(path):
    require(path.is_file(), "Falta el archivo: " + str(path.relative_to(ROOT)))
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def files_snapshot(paths):
    return {p.relative_to(ROOT).as_posix(): digest(p) for p in sorted(set(paths))}


def source_snapshot(layer):
    directory = project_path(layer["directory"])
    files = []
    for path in directory.rglob("*"):
        parts = path.relative_to(directory).parts
        if any(part in IGNORED or part == ".DS_Store" or part.startswith(".env") or part.endswith(".log") for part in parts):
            continue
        require(not path.is_symlink(), "No se aprueban enlaces simbólicos en código: " + str(path))
        if path.is_file():
            files.append(path)
    return files_snapshot(files)


def stage_files(stage):
    return [project_path(stage["directory"]) / stage["output"]] + [project_path(p) for p in stage.get("contracts", [])]


def status_document(stage, status=None):
    """Proyectar el estado del JSON debajo de stage, solo en el frontmatter."""
    path = stage_files(stage)[0]
    text = path.read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.*?)\n---(?=\n|\Z)", text, re.DOTALL)
    require(header is not None, "Falta el encabezado del documento madre: " + str(path.relative_to(ROOT)))
    lines = header.group(1).splitlines()
    require(sum(line.startswith("stage:") for line in lines) == 1,
            "El encabezado necesita un único stage: " + str(path.relative_to(ROOT)))
    lines = [line for line in lines if not line.startswith("status:")]
    index = next(i for i, line in enumerate(lines) if line.startswith("stage:"))
    lines.insert(index + 1, "status: " + (stage["status"] if status is None else status))
    return "---\n" + "\n".join(lines) + "\n---" + text[header.end():]


def check_status_header(stage):
    path = stage_files(stage)[0]
    require(path.read_text(encoding="utf-8") == status_document(stage),
            "status del encabezado desincronizado con el JSON: " + str(path.relative_to(ROOT)))


def complete_files(paths):
    for path in paths:
        digest(path)
        require(path.stat().st_size > 0, "Archivo vacío: " + str(path))
        if path.suffix.lower() in {".md", ".yaml", ".yml", ".json"}:
            require("<!-- ODISEO:PENDING -->" not in path.read_text(encoding="utf-8"),
                    "Completar la plantilla y retirar ODISEO:PENDING: " + str(path.relative_to(ROOT)))


def validate_structure(data):
    require(data.get("project", {}).get("workflowVersion") == "1.0.0", "workflowVersion no soportada.")
    policies = data.get("policies", {})
    for key, value in {"humanApprovalRequired": True, "allowAutomaticApproval": False,
                       "invalidateDependentStages": True, "verifyDocumentIntegrity": True}.items():
        require(policies.get(key) is value, "Política inválida: " + key)
    stages, layers = data["stages"], data["execution"]
    require(bool(stages), "No hay etapas.")
    orders = set()
    for name, stage in stages.items():
        require(stage["status"] in STAGE_STATES, "Estado inválido: " + name)
        require(stage["order"] not in orders, "Orden duplicado: " + name)
        orders.add(stage["order"])
        require(Path(stage["output"]).name == stage["output"], "output debe ser un nombre de archivo.")
        require(project_path(stage["skill"]).is_file(), "Falta la skill: " + name)
        require((project_path(stage["directory"]) / stage["materials"]).is_dir(), "Faltan materiales: " + name)
        for path in stage_files(stage):
            require(path.resolve().is_relative_to(ROOT.resolve()) and path.is_file(), "Contrato ausente o fuera del proyecto: " + str(path))
        for dep in stage["requires"]:
            require(dep in stages, "Dependencia inexistente: " + dep)
        for dep in stage.get("requiresExecution", []):
            require(dep in layers, "Capa inexistente: " + dep)
        require((stage["status"] == "approved") == (stage.get("approval") is not None), "Aprobación inconsistente: " + name)
    for name, layer in layers.items():
        require(layer["status"] in EXECUTION_STATES, "Estado técnico inválido: " + name)
        require(project_path(layer["directory"]).is_dir(), "Falta la carpeta de código: " + name)
        for field in ("planFile", "evidenceFile"):
            project_path(layer[field])
        for dep in layer["requires"]:
            require(dep in stages, "Dependencia técnica inexistente: " + dep)
        require((layer["status"] == "approved") == (layer.get("approval") is not None), "Aprobación técnica inconsistente: " + name)
    # Grafo conjunto: también detecta ciclos etapa -> ejecución -> etapa.
    graph = {"stage:" + n: ["stage:" + d for d in s["requires"]] +
             ["execution:" + d for d in s.get("requiresExecution", [])] for n, s in stages.items()}
    graph.update({"execution:" + n: ["stage:" + d for d in s["requires"]] for n, s in layers.items()})
    def visit(node, trail):
        require(node not in trail, "Ciclo de dependencias: " + " -> ".join(trail + [node]))
        for dependency in graph[node]:
            visit(dependency, trail + [node])
    for node in graph:
        visit(node, [])


def named(data, section, name):
    require(name in data[section], "Nombre desconocido en " + section + ": " + name)
    return data[section][name]


def dependency_hashes(data, item):
    result = {}
    for name in item["requires"]:
        stage = data["stages"][name]
        result[name] = files_snapshot(stage_files(stage))
    return result


def check_dependencies(data, item):
    for name in item["requires"]:
        check_stage(data, name, approved=True)
    for name in item.get("requiresExecution", []):
        check_execution(data, name, approved=True)


def check_stage(data, name, approved=False):
    stage = named(data, "stages", name)
    check_status_header(stage)
    if approved:
        require(stage["status"] == "approved", name + " no está aprobada (" + stage["status"] + ").")
    check_dependencies(data, stage)
    if stage["status"] == "approved":
        approval = stage["approval"]
        require(approval["documentHashes"] == files_snapshot(stage_files(stage)), "Cambió un documento aprobado de " + name + "; invalidar la etapa.")
        require(approval["dependencyHashes"] == dependency_hashes(data, stage), "Dependencias modificadas: " + name)
        for layer_name in stage.get("requiresExecution", []):
            require(approval.get("executionApprovals", {}).get(layer_name) == data["execution"][layer_name]["approval"],
                    "Ejecución modificada desde la aprobación: " + name)


def check_plan(data, layer):
    approval = layer.get("planApproval")
    require(approval is not None, "El plan requiere aprobación humana.")
    require(approval["planHash"] == digest(project_path(layer["planFile"])), "El plan aprobado cambió; volver a planning.")
    require(approval["dependencyHashes"] == dependency_hashes(data, layer), "El plan se apoya en especificaciones modificadas.")


def check_execution(data, name, approved=False):
    layer = named(data, "execution", name)
    if approved:
        require(layer["status"] == "approved", "Ejecución " + name + " no aprobada (" + layer["status"] + ").")
    check_dependencies(data, layer)
    if layer["status"] in {"implementing", "testing", "in_review", "changes_requested", "approved"}:
        check_plan(data, layer)
    if layer["status"] == "approved":
        approval = layer["approval"]
        require(approval["sourceHashes"] == source_snapshot(layer), "Cambió el código aprobado de " + name + "; invalidar la ejecución.")
        require(approval["evidenceHash"] == digest(project_path(layer["evidenceFile"])), "Cambió la evidencia de " + name)
        require(approval["dependencyHashes"] == dependency_hashes(data, layer), "Cambió la especificación de " + name)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z")


def change(item, status, by=None, reason=None, approval=None):
    event = {"at": now(), "from": item["status"], "to": status, "by": by, "reason": reason}
    if item.get("approval"):
        event["previousApproval"] = item["approval"]
    if approval:
        event["approval"] = approval
    item.setdefault("history", []).append(event)
    item["status"] = status
    item["approval"] = approval


def invalidate(data, section, name, reason):
    named(data, section, name)
    affected_stages = {name} if section == "stages" else set()
    affected_layers = {name} if section == "execution" else set()
    while True:
        before = (len(affected_stages), len(affected_layers))
        for n, stage in data["stages"].items():
            if set(stage["requires"]) & affected_stages or set(stage.get("requiresExecution", [])) & affected_layers:
                affected_stages.add(n)
        for n, layer in data["execution"].items():
            if set(layer["requires"]) & affected_stages:
                affected_layers.add(n)
        if before == (len(affected_stages), len(affected_layers)):
            break
    for group, names in (("stages", affected_stages), ("execution", affected_layers)):
        for n in sorted(names):
            item = data[group][n]
            if item["status"] != "pending":
                change(item, "outdated", reason=reason)
                if group == "execution":
                    item["planApproval"] = None
                print(group + "/" + n + " -> outdated")


def approval_identity(args):
    require(bool(args.by and args.by.strip()), "La aprobación necesita --by con el responsable humano.")
    return {"approvedBy": args.by.strip(), "approvedAt": now(), "notes": args.reason or ""}


def perform(data, args):
    command = args.command
    if command == "validate":
        for name, stage in data["stages"].items():
            check_status_header(stage)
            if stage["status"] != "pending" and stage["status"] != "outdated":
                check_stage(data, name)
        for name, layer in data["execution"].items():
            if layer["status"] not in {"pending", "outdated", "failed"}:
                check_execution(data, name)
        print("OK: estructura, estados y aprobaciones coherentes. No implica que el producto esté implementado.")
        return
    section = "execution" if args.execution else "stages"
    item = named(data, section, args.name)
    if command == "check":
        (check_execution if args.execution else check_stage)(data, args.name, approved=args.approved)
        print("OK: dependencias e integridad de " + args.name + ". Estado: " + item["status"])
    elif command == "invalidate":
        require(bool(args.reason), "La invalidación necesita --reason.")
        invalidate(data, section, args.name, args.reason)
    elif command == "reject":
        require(item["status"] == "in_review", "Solo se rechaza una etapa en in_review.")
        identity = approval_identity(args)
        require(bool(args.reason), "El rechazo necesita --reason.")
        change(item, "rejected", by=identity["approvedBy"], reason=args.reason)
    elif command == "approve":
        require(item["status"] == "in_review", "Solo se aprueba desde in_review.")
        check_dependencies(data, item)
        approval = approval_identity(args)
        if args.execution:
            check_plan(data, item)
            complete_files([project_path(item["evidenceFile"])])
            approval.update(sourceHashes=source_snapshot(item), evidenceHash=digest(project_path(item["evidenceFile"])),
                            dependencyHashes=dependency_hashes(data, item), planApproval=item["planApproval"])
            require(any(Path(p).name != "README.md" for p in approval["sourceHashes"]), "No hay implementación para aprobar.")
        else:
            paths = stage_files(item)
            complete_files(paths)
            mother = paths[0].read_text(encoding="utf-8")
            version = re.search(r"^version:\s*([^\n]+)", mother, re.MULTILINE)
            require(version is not None, "Falta version en el documento madre.")
            hashes = files_snapshot(paths)
            # La aprobación protege los bytes finales, incluido status: approved.
            hashes[paths[0].relative_to(ROOT).as_posix()] = "sha256:" + hashlib.sha256(
                status_document(item, "approved").encode("utf-8")).hexdigest()
            approval.update(documentVersion=version.group(1).strip().strip('\"\''),
                            documentHash=hashes[paths[0].relative_to(ROOT).as_posix()], documentHashes=hashes,
                            dependencyHashes=dependency_hashes(data, item),
                            executionApprovals={n: data["execution"][n]["approval"] for n in item.get("requiresExecution", [])})
        change(item, "approved", by=approval["approvedBy"], reason=args.reason, approval=approval)
    elif command == "approve-plan":
        require(args.execution and item["status"] == "plan_review", "El plan debe estar en plan_review.")
        check_dependencies(data, item)
        complete_files([project_path(item["planFile"])])
        approval = approval_identity(args)
        approval.update(planHash=digest(project_path(item["planFile"])), dependencyHashes=dependency_hashes(data, item))
        change(item, "implementing", by=approval["approvedBy"], reason="Plan aprobado")
        item["planApproval"] = approval
        item["history"][-1]["planApproval"] = approval
    elif command == "state":
        transitions = EXECUTION_TRANSITIONS if args.execution else STAGE_TRANSITIONS
        require(args.status in transitions[item["status"]], "Transición no permitida: " + item["status"] + " -> " + args.status)
        check_dependencies(data, item)
        if args.execution and args.status in {"implementing", "testing", "in_review", "changes_requested"}:
            check_plan(data, item)
        change(item, args.status, reason=args.reason)
        if args.execution and args.status == "planning":
            item["planApproval"] = None
    if command not in {"check", "validate", "invalidate"}:
        print(section + "/" + args.name + " -> " + item["status"])


@contextlib.contextmanager
def settings_lock():
    key = hashlib.sha256(os.path.normcase(str(SETTINGS)).encode()).hexdigest()[:24]
    lock = Path(tempfile.gettempdir()) / ("odiseo-" + key + ".lock")
    with lock.open("a+") as handle, file_lock(handle):
        yield


def save(data):
    updates = []
    for name, stage in data["stages"].items():
        path = stage_files(stage)[0]
        content = status_document(stage).encode("utf-8")
        if stage["status"] == "approved":
            require(stage["approval"]["documentHash"] == "sha256:" + hashlib.sha256(content).hexdigest(),
                    "Cambió un documento aprobado de " + name + "; invalidar la etapa.")
        if path.read_bytes() != content:
            updates.append((path, content))
    fd, temporary = tempfile.mkstemp(prefix=".odiseo-", suffix=".tmp", dir=ROOT)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        for path, content in updates:
            path.write_bytes(content)
        os.replace(temporary, SETTINGS)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "validate", "state", "approve", "reject", "invalidate", "approve-plan"])
    parser.add_argument("name", nargs="?")
    parser.add_argument("status", nargs="?")
    parser.add_argument("--execution", action="store_true", help="Operar sobre frontend/backend")
    parser.add_argument("--approved", action="store_true", help="Exigir que la propia etapa esté aprobada")
    parser.add_argument("--by", help="Nombre del profesional que autoriza; no autentica su identidad")
    parser.add_argument("--reason", help="Motivo u observaciones")
    args = parser.parse_args()
    try:
        require(args.command == "validate" or args.name is not None, "Falta el nombre de etapa o ejecución.")
        with settings_lock():
            data = json.loads(SETTINGS.read_text(encoding="utf-8"))
            validate_structure(data)
            perform(data, args)
            if args.command not in {"check", "validate"}:
                validate_structure(data)
                save(data)
        return 0
    except (WorkflowError, OSError, ValueError, KeyError, TypeError, RecursionError) as error:
        print("ERROR: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
