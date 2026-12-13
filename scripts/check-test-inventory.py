#!/usr/bin/env python3
"""Validate test paths referenced by the Alvin Makefile and release list."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MAKEFILE = ROOT / "src/alvin/Makefile"
TEST_LIST = ROOT / "src/alvin/tests/tests.lst"


def variable_items(source: str, name: str) -> list[str]:
    lines = source.splitlines()
    prefix = re.compile(rf"^{re.escape(name)}\s*=\s*\\\s*$")
    for index, line in enumerate(lines):
        if not prefix.match(line):
            continue
        values: list[str] = []
        for item in lines[index + 1 :]:
            stripped = item.strip()
            if not stripped:
                continue
            continued = stripped.endswith("\\")
            token_line = stripped[:-1].strip() if continued else stripped
            values.extend(token_line.split())
            if not continued:
                break
        return values
    raise ValueError(f"Makefile variable {name} was not found")


def main() -> int:
    source = MAKEFILE.read_text(encoding="utf-8")
    errors: list[str] = []

    for variable in ("TESTS", "TESTS2"):
        for relative in variable_items(source, variable):
            if not (MAKEFILE.parent / relative).is_file():
                errors.append(f"{variable} references missing file: {relative}")

    for entry in TEST_LIST.read_text(encoding="utf-8").splitlines():
        entry = entry.strip()
        if entry and not (TEST_LIST.parent / entry).is_file():
            errors.append(f"tests.lst references missing file: {entry}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print("Alvin test inventory: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
