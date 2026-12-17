#!/usr/bin/env python3
"""Punto de entrada de Odiseo disponible con Python en todos los sistemas."""
import os
from pathlib import Path
import subprocess
import sys


USAGE = """Uso:
  odiseo <codex|claude|copilot|cursor|auto> <tarea> <capa> "pedido"
  odiseo <tarea> <capa> "pedido"                  # proveedor configurado
  odiseo <proveedor> <chat|explain|commit|pr> "pedido"

Tareas técnicas (requieren capa):
  planning feature fix debug refactor lint types playwright-test
  test testing playwright-debug review audit suggestions

Opciones:
  --dry, --dry-run, -d       Vista previa sin cambiar estados ni invocar proveedores
  --model, -m MODELO         Seleccionar el modelo del proveedor
  --planning, -p true|false  HTML navegable (por defecto solo durante planning)

El proyecto se busca desde la carpeta actual hacia sus padres.
ODISEO_PROJECT_ROOT permite indicar explícitamente otra raíz.
"""


def project_root():
    override = os.environ.get("ODISEO_PROJECT_ROOT")
    if override:
        candidate = Path(override).expanduser().resolve()
        if not candidate.is_dir():
            raise RuntimeError("La raíz indicada no es una carpeta: " + str(candidate))
        candidates = [candidate]
    else:
        current = Path.cwd().resolve()
        candidates = [current, *current.parents]

    for candidate in candidates:
        if (candidate / "odiseo.settings.json").is_file():
            if not (candidate / "scripts/runtime.py").is_file():
                raise RuntimeError("Falta scripts/runtime.py en " + str(candidate))
            return candidate
    raise RuntimeError("No se encontró un proyecto Odiseo. Ejecutá desde su raíz o una subcarpeta.")


def main():
    arguments = sys.argv[1:]
    if not arguments or arguments[0] in {"--help", "-h"}:
        print(USAGE)
        return 0
    try:
        root = project_root()
    except RuntimeError as error:
        print("ERROR: " + str(error), file=sys.stderr)
        return 1
    command = [sys.executable, "-B", str(root / "scripts/runtime.py"),
               "--project-root", str(root), *arguments]
    return subprocess.run(command, cwd=root).returncode


if __name__ == "__main__":
    sys.exit(main())
