"""Pyvot ile birlikte dağıtılan bileşenlerin lisans metinlerini toplar.

Kullanım: python scripts/third_party_notices.py [ÇIKTI_KLASÖRÜ]   (varsayılan: dist/Pyvot)

Yazılanlar:
  LICENSE.txt               Pyvot'un lisansı (GPL-3.0-or-later)
  THIRD_PARTY_NOTICES.txt   uygulamanın içindeki her bileşenin lisansı

Bir bileşenin lisans metni bulunamazsa hiçbir şey yazmaz ve 1 ile çıkar; böylece
lisanssız bir parça sessizce dağıtılmaz.
"""

from __future__ import annotations

import shutil
import sys
import sysconfig
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LICENSES = ROOT / "licenses"
MONACO = ROOT / "src" / "pyvot" / "web" / "monaco"
RULE = "=" * 78
SOURCE_URL = "https://github.com/yunusemrecan/ahmetproje"

QT_DISTS = ("PySide6_Essentials", "PySide6_Addons", "PySide6_WebEngine", "shiboken6")
# Uygulamanın içine giren Python paketleri (uv ve Ruff çalıştırılabilir olarak).
PYTHON_DISTS = ("packaging", "uv", "ruff")


class Missing(Exception):
    pass


def _utf8_output() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def read(path: Path) -> str:
    if not path.is_file():
        raise Missing(str(path))
    return path.read_text(encoding="utf-8", errors="replace").strip()


def dist_license_texts(name: str) -> tuple[metadata.Distribution, list[tuple[str, str]]]:
    dist = metadata.distribution(name)
    texts = []
    for file in dist.files or []:
        upper = file.name.upper()
        if any(key in upper for key in ("LICENSE", "LICENCE", "COPYING", "NOTICE")):
            texts.append((file.name, Path(dist.locate_file(file)).read_text(encoding="utf-8", errors="replace").strip()))
    if not texts:
        raise Missing(f"{name}: lisans dosyası yok")
    return dist, texts


def label(dist: metadata.Distribution) -> str:
    meta = dist.metadata
    expression = (meta.get("License-Expression") or "").strip()
    if expression:
        return expression
    text = (meta.get("License") or "").strip()
    return text.splitlines()[0] if text else ""


def python_license() -> str:
    candidates = [
        Path(sys.base_prefix) / "LICENSE.txt",  # Windows (python.org)
        Path(sysconfig.get_paths()["stdlib"]) / "LICENSE.txt",  # Linux/macOS
    ]
    for path in candidates:
        if path.is_file():
            return read(path)
    raise Missing("Python LICENSE.txt")


def section(title: str, subtitle: str, *bodies: str) -> str:
    parts = [RULE, title, subtitle, RULE, ""]
    for body in bodies:
        parts += [body, ""]
    return "\n".join(parts)


def build() -> str:
    out = [
        "Pyvot — üçüncü taraf lisansları / third-party notices",
        "",
        "Pyvot, GNU General Public License sürüm 3 ya da (isteğinize göre) daha",
        "sonraki bir sürümle lisanslanmıştır; bkz. LICENSE.txt.",
        f"Pyvot'un kaynak kodu: {SOURCE_URL}",
        "",
        "Pyvot ile birlikte aşağıdaki bileşenler dağıtılır. Her birinin telif",
        "hakkı sahiplerine aittir ve kendi lisansıyla kullanılır.",
        "",
    ]

    version = ".".join(map(str, sys.version_info[:3]))
    out.append(section(f"Python {version}", "PSF-2.0 (Python Software Foundation License) ve içerdiği bileşenler", python_license()))

    qt_versions = ", ".join(f"{name} {metadata.version(name)}" for name in QT_DISTS)
    out.append(
        section(
            "Qt 6, Qt for Python (PySide6, Shiboken6), Qt WebEngine",
            f"LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only — {qt_versions}",
            read(LICENSES / "qt-notice.txt"),
            read(LICENSES / "LGPL-3.0.txt"),
        )
    )
    out.append(section("Chromium (Qt WebEngine içinde)", "BSD-3-Clause", read(LICENSES / "chromium-LICENSE.txt")))
    monaco_version = read(MONACO / "VERSION")
    out.append(
        section(
            f"Monaco Editor {monaco_version}",
            "MIT — https://github.com/microsoft/monaco-editor",
            read(MONACO / "LICENSE"),
            read(MONACO / "ThirdPartyNotices.txt"),
        )
    )
    for name in PYTHON_DISTS:
        dist, texts = dist_license_texts(name)
        bodies = [f"--- {file} ---\n{text}" for file, text in texts]
        out.append(section(f"{dist.metadata['Name']} {dist.version}", label(dist), *bodies))
    out.append(
        section(
            "Microsoft Visual C++ çalışma zamanı / runtime",
            "vcruntime140*.dll, msvcp140*.dll, concrt140.dll …",
            "Bu dosyalar Microsoft Corporation'ın Visual C++ Redistributable paketinin\n"
            "parçalarıdır ve Microsoft'un yeniden dağıtıma izin veren yazılım lisans\n"
            "koşullarıyla, Qt for Python ve Python ile birlikte dağıtılır.\n"
            "These files are part of Microsoft Corporation's Visual C++ Redistributable\n"
            "and are distributed with Qt for Python and Python under Microsoft's\n"
            "software license terms, which permit their redistribution.",
        )
    )
    dist, texts = dist_license_texts("pyinstaller")
    out.append(
        section(
            f"PyInstaller {dist.version} (yalnızca başlatıcı / bootloader)",
            "GPL-2.0-or-later, Pyvot gibi programların herhangi bir lisansla dağıtılmasına izin veren istisnayla",
            *(text for _file, text in texts),
        )
    )
    return "\n".join(out)


def main() -> int:
    _utf8_output()
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "Pyvot"
    try:
        notices = build()
        if not (ROOT / "LICENSE").is_file():
            raise Missing("LICENSE")
    except (Missing, metadata.PackageNotFoundError) as exc:
        print(f"Lisans metni bulunamadı: {exc}", file=sys.stderr)
        return 1
    target.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "LICENSE", target / "LICENSE.txt")  # birebir kopya
    (target / "THIRD_PARTY_NOTICES.txt").write_text(notices + "\n", encoding="utf-8")
    print(f"{target / 'THIRD_PARTY_NOTICES.txt'} yazıldı ({len(notices) // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
