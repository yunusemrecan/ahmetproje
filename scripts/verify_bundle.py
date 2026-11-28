"""Paketlenmiş uygulamadaki her dosyanın THIRD_PARTY_NOTICES.txt kapsamında olduğunu denetler.

Kullanım: python scripts/verify_bundle.py [dist/Pyvot] [build/pyvot]

- Windows'ta: her .dll/.pyd/.exe dosyası bilinen bir bileşene ait olmalı.
- Her işletim sisteminde: pakete giren Python modülleri (standart kitaplık dışı)
  bilinen paketlerden olmalı.
Bilinmeyen bir dosya ya da modül varsa listeler ve 1 ile çıkar; böylece lisansı
listelenmemiş bir parça fark edilmeden dağıtılmaz.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (desen, bileşen) — desen, paket klasörüne göre göreli yola (küçük harf, "/") uygulanır.
BINARY_RULES: list[tuple[str, str]] = [
    (r"^pyvot\.exe$", "PyInstaller başlatıcısı"),
    (r"^uv\.exe$|^uvx\.exe$", "uv"),
    (r"^ruff\.exe$", "Ruff"),
    (r"^_internal/python3\d*\.dll$", "Python"),
    (r"^_internal/(lib)?(crypto|ssl)-[\w-]+\.dll$", "Python (OpenSSL)"),
    (r"^_internal/libffi-\d+\.dll$", "Python (libffi)"),
    (r"^_internal/sqlite3\.dll$", "Python (SQLite)"),
    (r"^_internal/[\w.]+\.pyd$", "Python standart kitaplığı"),
    (r"^_internal/(vcruntime140(_1)?|msvcp140(_\d+|_codecvt_ids)?|concrt140|vccorlib140|vcomp140|vcamp140)\.dll$", "Microsoft Visual C++ çalışma zamanı"),
    (r"^_internal/(api-ms-win-[\w-]+|ucrtbase)\.dll$", "Microsoft Visual C++ çalışma zamanı"),
    (r"^_internal/pyside6/.*\.(dll|pyd|exe)$", "Qt / PySide6"),
    (r"^_internal/shiboken6/.*\.(dll|pyd)$", "Qt / PySide6"),
]
# Qt klasöründe bulunsalar da Qt'nin lisansıyla gelmeyen ve listede olmayan dosyalar:
# pakete hiç girmemeli (pyvot.spec bunları dışarıda bırakır).
FORBIDDEN = re.compile(r"(^|/)(opengl32sw|(avcodec|avformat|avutil|swresample|swscale)-\d+)\.dll$")
# Standart kitaplık dışında pakete girmesine izin verilen Python paketleri.
PYTHON_PACKAGES = {"PySide6", "shiboken6", "packaging", "pyvot", "ruff", "uv"}
PYINSTALLER_INTERNAL = re.compile(r"^(_pyi_|pyi_|_pyimod|pyimod)")


def classify(relative: str) -> str | None:
    if FORBIDDEN.search(relative):
        return None
    for pattern, component in BINARY_RULES:
        if re.search(pattern, relative):
            return component
    return None


def check_binaries(bundle: Path) -> list[str]:
    unknown = []
    for path in sorted(bundle.rglob("*")):
        if path.suffix.lower() in (".dll", ".pyd", ".exe") and path.is_file():
            relative = path.relative_to(bundle).as_posix().lower()
            if classify(relative) is None:
                unknown.append(relative)
    return unknown


def check_python_modules(pyz: Path) -> list[str]:
    from PyInstaller.archive.readers import ZlibArchiveReader

    tops = {name.split(".")[0] for name in ZlibArchiveReader(str(pyz)).toc}
    stdlib = set(sys.stdlib_module_names)
    return sorted(
        t for t in tops
        if t not in stdlib and t not in PYTHON_PACKAGES and not t.startswith("_sysconfigdata") and not PYINSTALLER_INTERNAL.match(t)
    )


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    bundle = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "Pyvot"
    build = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "pyvot"
    problems = []
    if not (bundle / "THIRD_PARTY_NOTICES.txt").is_file():
        problems.append("THIRD_PARTY_NOTICES.txt yok (önce scripts/third_party_notices.py)")
    if sys.platform == "win32":
        problems += [f"listelenmemiş dosya: {name}" for name in check_binaries(bundle)]
    pyz = next(iter(build.glob("PYZ-*.pyz")), None)
    if pyz is None:
        problems.append(f"PYZ arşivi bulunamadı: {build}")
    else:
        problems += [f"listelenmemiş Python paketi: {name}" for name in check_python_modules(pyz)]
    if problems:
        print("Paket, lisans listesiyle eşleşmiyor:", file=sys.stderr)
        for line in problems:
            print("  - " + line, file=sys.stderr)
        return 1
    print("Paketteki her dosya ve Python paketi lisans listesinde.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
