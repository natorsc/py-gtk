# -*- coding: utf-8 -*-
"""Compile Blueprint (.blp) files into GTK UI (.ui) files."""

import shutil
import subprocess
import sys
from pathlib import Path

_SYSTEM_COMPILER = shutil.which("blueprint-compiler")
_WINDOWS_FALLBACK = r"C:\msys64\ucrt64\bin\blueprint-compiler"


def _get_compiler_cmd() -> list[str]:
    if _SYSTEM_COMPILER:
        return [_SYSTEM_COMPILER]
    return [sys.executable, _WINDOWS_FALLBACK]


def blp_to_ui(file: Path) -> None:
    print("[[!] Converting (blp -> ui), please wait... [!]")

    output = file.parent / f"{file.stem}.ui"

    cmd = [
        *_get_compiler_cmd(),
        "compile",
        "--output",
        str(output),
        str(file),
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        print(result.stderr)
        raise RuntimeError("blueprint-compiler failed")

    print("[!] Conversion finished [!]")


if __name__ == "__main__":
    pass
