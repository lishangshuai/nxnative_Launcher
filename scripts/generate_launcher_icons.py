#!/usr/bin/env python3
"""Regenerate the macOS launcher's PNG and ICNS resources on a Mac."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "dm" / "mac"))
from pack_app import make_icns


def main():
    gui = ROOT / "gui"
    resources = gui / "Resources"
    appearances = ("Default", "Dark", "ClearLight", "ClearDark", "TintedLight", "TintedDark")
    with tempfile.TemporaryDirectory(dir=resources) as temp:
        output = Path(temp)
        for appearance in appearances:
            source = gui / "Icons" / f"NxNative_Launcher-iOS-{appearance}-1024@1x.png"
            png = output / f"AppIcon-{appearance}.png"
            # The full-bleed artwork sits inside a 100 px transparent margin on macOS.
            subprocess.run(["sips", "-z", "824", "824", "-p", "1024", "1024",
                            source, "--out", png], check=True)
            make_icns(png, png.with_suffix(".icns"))

        aliases = {"AppIcon": "Default", "AppIcon-Light": "Default", "AppIcon-Mono": "TintedDark"}
        for name, appearance in aliases.items():
            for suffix in (".png", ".icns"):
                shutil.copyfile(output / f"AppIcon-{appearance}{suffix}", output / f"{name}{suffix}")

        for asset in output.iterdir():
            asset.replace(resources / asset.name)


if __name__ == "__main__":
    main()
