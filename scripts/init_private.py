#!/usr/bin/env python3
"""Reconstruye recursos locales faltantes sin sobrescribirlos."""
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    source = root / "templates/ai-private"
    destination = root / ".ai-private"
    if destination.is_symlink():
        raise SystemExit("ERROR: .ai-private no puede ser un enlace simbólico.")
    count = 0
    for file in sorted(source.rglob("*")):
        if not file.is_file():
            continue
        target = destination / file.relative_to(source)
        if not target.resolve().is_relative_to(root):
            raise SystemExit("ERROR: ruta de destino fuera del proyecto.")
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            with target.open("xb") as handle:
                handle.write(file.read_bytes())
            count += 1
    print("OK: %d archivos locales creados; los existentes se conservaron." % count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
