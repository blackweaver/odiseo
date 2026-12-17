"""Pruebas de comportamiento en copias temporales; nunca aprueban el proyecto real."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


PROJECT = Path(__file__).resolve().parents[1]


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="odiseo test ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "proyecto con espacios"
        shutil.copytree(PROJECT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", "node_modules"))
        # Las pruebas no dependen del progreso real del proyecto del usuario.
        data = self.data()
        for item in list(data["stages"].values()) + list(data["execution"].values()):
            item.update(status="pending", approval=None, history=[])
            if "planApproval" in item:
                item["planApproval"] = None
        self.write_data(data)
        # Un proyecto ya consolidado también debe poder ejecutar esta suite.
        for name, stage in data["stages"].items():
            mother = self.root / stage["directory"] / stage["output"]
            mother.write_text("---\nstage: " + name + "\nstatus: pending\nversion: 0.1.0\n---\n\n<!-- ODISEO:PENDING -->\n\nFixture sintética.\n")
        for layer in data["execution"].values():
            plan = self.root / layer["planFile"]
            plan.parent.mkdir(parents=True, exist_ok=True)
            plan.write_text("<!-- ODISEO:PENDING -->\nPlan sintético sin completar.\n")

    def run_control(self, command, *args, success=True):
        result = subprocess.run([sys.executable, str(self.root / "scripts/workflow.py"), command, *args],
                                cwd=self.temp.name, text=True, capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def data(self):
        return json.loads((self.root / "odiseo.settings.json").read_text())

    def write_data(self, data):
        (self.root / "odiseo.settings.json").write_text(json.dumps(data))

    def complete_stage(self, name):
        stage = self.data()["stages"][name]
        paths = [self.root / stage["directory"] / stage["output"]]
        paths += [self.root / p for p in stage["contracts"]]
        for path in paths:
            path.write_text(path.read_text().replace("<!-- ODISEO:PENDING -->", "Fixture sintética para pruebas del control."))

    def approve_stage(self, name):
        self.run_control("state", name, "in_progress")
        self.complete_stage(name)
        self.run_control("state", name, "in_review")
        self.run_control("approve", name, "--by", "Profesional de prueba")

    def assert_status_header(self, name):
        stage = self.data()["stages"][name]
        text = (self.root / stage["directory"] / stage["output"]).read_text()
        self.assertIn("stage: " + name + "\nstatus: " + stage["status"] + "\n", text)
        self.assertEqual(text.count("\nstatus:"), 1)

    def test_status_header_tracks_transitions_without_changing_body(self):
        path = self.root / "stages/01-analysis/ANALYSIS.md"
        body = path.read_text().split("\n---\n", 1)[1]
        for status in ("in_progress", "failed", "in_progress", "in_review"):
            self.run_control("state", "analysis", status)
            self.assert_status_header("analysis")
            self.assertEqual(path.read_text().split("\n---\n", 1)[1], body)
        before = path.read_bytes()
        self.run_control("approve", "analysis", "--by", "Prueba", success=False)
        self.assertEqual(path.read_bytes(), before)

    def test_status_header_mismatch_fails_checks_without_writing(self):
        path = self.root / "stages/01-analysis/ANALYSIS.md"
        for header in ("status: approved", "", "status: pending\nstatus: pending"):
            text = path.read_text()
            path.write_text(text.replace("status: pending", header, 1))
            before = path.read_bytes()
            settings = (self.root / "odiseo.settings.json").read_bytes()
            result = self.run_control("validate", success=False)
            self.assertIn("desincronizado", result.stderr)
            self.run_control("check", "analysis", success=False)
            self.assertEqual(path.read_bytes(), before)
            self.assertEqual((self.root / "odiseo.settings.json").read_bytes(), settings)
            path.write_text(text)

    def approve_specification(self):
        for name in ("analysis", "requirements", "design", "architecture", "specification"):
            self.approve_stage(name)

    def approve_execution(self, name):
        self.run_control("state", name, "planning", "--execution")
        layer = self.data()["execution"][name]
        plan = self.root / layer["planFile"]
        plan.write_text("# Plan sintético\n\nFeature REQ-001; implementar y verificar suma.\n")
        self.run_control("state", name, "plan_review", "--execution")
        self.run_control("approve-plan", name, "--execution", "--by", "Profesional de prueba")
        (self.root / name / "example.py").write_text("def add(a, b):\n    return a + b\n")
        self.run_control("state", name, "testing", "--execution")
        self.run_control("state", name, "in_review", "--execution")
        (self.root / layer["evidenceFile"]).write_text("# Evidencia sintética\n\nFixture del control; no representa pruebas del producto.\n")
        self.run_control("approve", name, "--execution", "--by", "Profesional de prueba")

    def test_initial_project_is_valid_but_requirements_are_blocked(self):
        self.run_control("validate")
        self.run_control("check", "analysis")
        result = self.run_control("check", "requirements", success=False)
        self.assertIn("analysis no está aprobada", result.stderr)
        self.run_control("check", "analysis", "--approved", success=False)

    def test_rejects_shortcuts_and_unfinished_templates_without_writing(self):
        original = (self.root / "odiseo.settings.json").read_bytes()
        self.run_control("state", "analysis", "approved", success=False)
        self.assertEqual(original, (self.root / "odiseo.settings.json").read_bytes())
        self.run_control("state", "analysis", "in_progress")
        self.run_control("state", "analysis", "in_review")
        self.run_control("approve", "analysis", "--by", "Prueba", success=False)
        self.complete_stage("analysis")
        self.run_control("approve", "analysis", success=False)
        self.assertEqual(self.data()["stages"]["analysis"]["status"], "in_review")

    def test_approval_records_exact_hash_and_unlocks_next_stage(self):
        self.approve_stage("analysis")
        self.assert_status_header("analysis")
        stage = self.data()["stages"]["analysis"]
        path = self.root / stage["directory"] / stage["output"]
        expected = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(stage["approval"]["documentHash"], expected)
        self.assertEqual(stage["approval"]["approvedBy"], "Profesional de prueba")
        self.assertTrue(stage["approval"]["approvedAt"].endswith("Z"))
        self.run_control("check", "requirements")
        self.run_control("state", "analysis", "in_progress", success=False)

    def test_modified_approved_mother_blocks_recursively_without_mutating(self):
        self.approve_specification()
        stage = self.data()["stages"]["analysis"]
        path = self.root / stage["directory"] / stage["output"]
        path.write_text(path.read_text() + "\nCambio posterior.\n")
        original = (self.root / "odiseo.settings.json").read_bytes()
        self.run_control("check", "frontend", "--execution", success=False)
        self.run_control("validate", success=False)
        self.assertEqual(original, (self.root / "odiseo.settings.json").read_bytes())

    def test_auxiliary_contract_changes_are_detected_but_raw_material_is_not_a_contract(self):
        # Los auxiliares normativos son opcionales y se declaran expresamente.
        contract = self.root / "stages/05-specification/docs/mi-contrato.md"
        contract.write_text("Contrato sintético para verificar integridad.\n")
        data = self.data()
        data["stages"]["specification"]["contracts"].append(str(contract.relative_to(self.root)))
        self.write_data(data)
        self.approve_specification()
        raw = self.root / "stages/01-analysis/docs/mis-notas.md"
        raw.write_text("Nota adicional, sin formato ni nombre obligatorio.\n")
        self.run_control("check", "specification", "--approved")
        contract.write_text(contract.read_text() + "\nCambio de contrato aprobado.\n")
        self.run_control("check", "frontend", "--execution", success=False)

    def test_free_materials_and_only_mother_document_allow_next_stage(self):
        docs = self.root / "stages/01-analysis/docs"
        (docs / "mi-idea.md").write_text("Descripción libre del proyecto.\n")
        (docs / "mis-referencias.md").write_text("Referencias sin plantilla fija.\n")
        (docs / "logo.png").write_bytes(b"synthetic-image-fixture")
        self.approve_stage("analysis")
        self.run_control("check", "requirements")
        data = self.data()
        self.assertEqual(data["stages"]["analysis"]["contracts"], [])
        self.assertEqual(len(data["stages"]["analysis"]["approval"]["documentHashes"]), 1)
        self.approve_specification_remaining()
        self.run_control("check", "frontend", "--execution")

    def approve_specification_remaining(self):
        for name in ("requirements", "design", "architecture", "specification"):
            self.approve_stage(name)

    def test_rejection_requires_reason_and_can_be_corrected(self):
        self.run_control("state", "analysis", "in_progress")
        self.run_control("state", "analysis", "in_review")
        self.run_control("reject", "analysis", "--by", "Prueba", success=False)
        self.run_control("reject", "analysis", "--by", "Prueba", "--reason", "Corregir alcance")
        self.assertEqual(self.data()["stages"]["analysis"]["status"], "rejected")
        self.assert_status_header("analysis")
        self.run_control("state", "analysis", "in_progress")

    def test_invalidation_propagates_to_started_work_and_preserves_pending(self):
        self.approve_specification()
        self.run_control("state", "frontend", "planning", "--execution")
        self.run_control("invalidate", "analysis", "--reason", "Cambio de alcance")
        data = self.data()
        for name in ("analysis", "requirements", "design", "architecture", "specification"):
            self.assert_status_header(name)
            self.assertEqual(data["stages"][name]["status"], "outdated")
            self.assertIsNone(data["stages"][name]["approval"])
            self.assertIn("previousApproval", data["stages"][name]["history"][-1])
        self.assertEqual(data["execution"]["frontend"]["status"], "outdated")
        self.assertEqual(data["execution"]["backend"]["status"], "pending")
        self.assertEqual(data["stages"]["delivery"]["status"], "pending")
        self.assert_status_header("delivery")
        self.run_control("validate")
        self.run_control("state", "requirements", "in_progress", success=False)
        self.run_control("state", "analysis", "in_progress")

    def test_implementation_requires_a_reviewed_unchanged_plan(self):
        self.approve_specification()
        self.run_control("state", "frontend", "planning", "--execution")
        self.run_control("state", "frontend", "plan_review", "--execution")
        self.run_control("state", "frontend", "implementing", "--execution", success=False)
        self.run_control("approve-plan", "frontend", "--execution", "--by", "Prueba", success=False)
        plan = self.root / self.data()["execution"]["frontend"]["planFile"]
        plan.write_text("Plan sintético completo\n")
        self.run_control("approve-plan", "frontend", "--execution", "--by", "Prueba")
        plan.write_text("Cambio al plan aprobado\n")
        self.run_control("state", "frontend", "testing", "--execution", success=False)
        self.run_control("validate", success=False)

    def test_delivery_uses_configured_layers_and_detects_code_and_evidence_changes(self):
        data = self.data()
        data["stages"]["delivery"]["requiresExecution"] = ["frontend", "backend"]
        self.write_data(data)
        self.approve_specification()
        self.run_control("check", "delivery", success=False)
        self.approve_execution("frontend")
        self.run_control("check", "delivery", success=False)
        self.approve_execution("backend")
        self.approve_stage("delivery")
        self.run_control("validate")
        code = self.root / "frontend/example.py"
        original = code.read_text()
        code.write_text(original + "\n# modificado\n")
        self.run_control("check", "delivery", "--approved", success=False)
        code.write_text(original)
        evidence = self.root / self.data()["execution"]["frontend"]["evidenceFile"]
        evidence.write_text(evidence.read_text() + "\nCambio de evidencia.\n")
        self.run_control("check", "delivery", "--approved", success=False)
        self.run_control("invalidate", "frontend", "--execution", "--reason", "Revisar resultado")
        self.assert_status_header("delivery")
        data = self.data()
        self.assertEqual(data["execution"]["frontend"]["status"], "outdated")
        self.assertEqual(data["stages"]["delivery"]["status"], "outdated")
        self.assertEqual(data["execution"]["backend"]["status"], "approved")
        self.run_control("validate")

    def test_static_page_delivery_requires_frontend_without_backend_approval(self):
        data = self.data()
        self.assertEqual(data["stages"]["delivery"]["requiresExecution"], ["frontend"])
        self.assertEqual(data["stages"]["specification"]["contracts"], [])
        self.approve_specification()
        self.run_control("check", "delivery", success=False)
        self.approve_execution("frontend")
        self.run_control("check", "delivery")
        self.approve_stage("delivery")
        self.assertEqual(self.data()["execution"]["backend"]["status"], "pending")
        self.assertEqual(self.data()["execution"]["frontend"]["evidenceFile"],
                         "stages/06-delivery/docs/frontend-evidence.md")
        self.run_control("validate")

    def test_graph_cycles_and_paths_outside_project_are_rejected(self):
        data = self.data()
        data["stages"]["analysis"]["requires"] = ["delivery"]
        self.write_data(data)
        result = self.run_control("validate", success=False)
        self.assertIn("Ciclo", result.stderr)
        data["stages"]["analysis"]["requires"] = []
        data["stages"]["specification"]["contracts"] = ["../outside.md"]
        self.write_data(data)
        self.run_control("validate", success=False)

    def test_private_initializer_restores_missing_resources_without_overwriting(self):
        private = self.root / ".ai-private"
        shutil.rmtree(private)
        script = self.root / "scripts/init_private.py"
        subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
        config = private / "config/providers.json"
        config.write_text('{"custom": true}\n')
        subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
        self.assertEqual(json.loads(config.read_text()), {"custom": True})
        self.assertTrue((private / "planning/frontend/PLAN.md").is_file())

    def test_python_workflow_entrypoint_works_outside_project_with_spaces(self):
        result = subprocess.run([sys.executable, str(self.root / "scripts/workflow.py"), "check", "analysis"],
                                cwd=self.temp.name, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        result = subprocess.run([sys.executable, str(self.root / "scripts/workflow.py"), "state", "frontend", "planning", "--execution"],
                                cwd=self.temp.name, text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)

    def test_python_launcher_finds_project_from_explicit_root_outside_it(self):
        environment = dict(os.environ, ODISEO_PROJECT_ROOT=str(self.root))
        result = subprocess.run([sys.executable, str(self.root / "odiseo.py"), "codex", "--dry"],
                                cwd=self.temp.name, env=environment, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("DRY RUN", result.stdout)

    def test_portable_file_lock_rejects_concurrent_process(self):
        lock_path = Path(self.temp.name) / "portable.lock"
        worker = (
            "import sys,time; sys.path.insert(0,sys.argv[1]); "
            "from portable_lock import file_lock; "
            "handle=open(sys.argv[2],'a+'); "
            "lock=file_lock(handle); lock.__enter__(); "
            "print('locked',flush=True); time.sleep(10)"
        )
        process = subprocess.Popen([sys.executable, "-c", worker, str(self.root / "scripts"), str(lock_path)],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            self.assertEqual(process.stdout.readline().strip(), "locked")
            sys.path.insert(0, str(PROJECT / "scripts"))
            from portable_lock import file_lock
            with lock_path.open("a+") as handle:
                with self.assertRaises(BlockingIOError):
                    with file_lock(handle, blocking=False):
                        pass
        finally:
            process.terminate()
            process.wait(timeout=5)
            process.stdout.close()
            process.stderr.close()


if __name__ == "__main__":
    unittest.main()
