"""Lisans dosyaları ve üçüncü taraf bildirimleri."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_project_is_gpl3_or_later():
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "GNU GENERAL PUBLIC LICENSE" in text and "Version 3, 29 June 2007" in text
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["license"] == "GPL-3.0-or-later"


def test_bundled_license_texts_exist():
    for name in ("LGPL-3.0.txt", "chromium-LICENSE.txt", "qt-notice.txt"):
        assert (ROOT / "licenses" / name).stat().st_size > 500, name
    assert "GNU LESSER GENERAL PUBLIC LICENSE" in (ROOT / "licenses" / "LGPL-3.0.txt").read_text(encoding="utf-8")


def test_installer_shows_license():
    assert "LicenseFile=..\\LICENSE" in (ROOT / "installer" / "pyvot.iss").read_text(encoding="utf-8")


@pytest.mark.skipif(importlib.util.find_spec("PyInstaller") is None, reason="yalnızca derleme ortamında (PyInstaller)")
def test_third_party_notices_cover_every_bundled_component(tmp_path):
    if not (ROOT / "src" / "pyvot" / "web" / "monaco" / "ThirdPartyNotices.txt").exists():
        pytest.skip("Monaco yok")
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "third_party_notices.py"), str(tmp_path)],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stderr
    notices = (tmp_path / "THIRD_PARTY_NOTICES.txt").read_text(encoding="utf-8")
    for needle in ("Python", "PySide6_WebEngine", "GNU LESSER GENERAL PUBLIC LICENSE", "Chromium", "Monaco Editor",
                   "uv ", "ruff ", "packaging ", "PyInstaller", "Bootloader Exception"):
        assert needle in notices, needle
    assert (tmp_path / "LICENSE.txt").read_text(encoding="utf-8").startswith("                    GNU GENERAL PUBLIC LICENSE")


def test_bundle_verifier_classifies_windows_files():
    sys.path.insert(0, str(ROOT / "scripts"))
    try:
        import verify_bundle as v
    finally:
        sys.path.pop(0)
    known = [
        "pyvot.exe", "uv.exe", "ruff.exe", "_internal/python313.dll", "_internal/libcrypto-3.dll",
        "_internal/_ssl.pyd", "_internal/vcruntime140_1.dll", "_internal/pyside6/qt6webenginecore.dll",
        "_internal/pyside6/qtwebengineprocess.exe", "_internal/shiboken6/shiboken6.abi3.dll",
    ]
    for name in known:
        assert v.classify(name) is not None, name
    # Lisans listesinde olmayan ya da hiç dağıtılmaması gerekenler yakalanmalı.
    for name in ("_internal/foo.dll", "_internal/pyside6/opengl32sw.dll", "_internal/pyside6/avcodec-63.dll", "other.exe"):
        assert v.classify(name) is None, name
