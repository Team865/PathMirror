from argparse import ArgumentParser
import os
import shutil
import zipfile

import PyInstaller.__main__

def build_onedir(app_name: str, base_opts: list[str]):
    PyInstaller.__main__.run([
        *base_opts,
        "-n", app_name,
        "--onedir"
    ])

    with zipfile.ZipFile(f"dist/{app_name}.zip", "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zip:
        for root, _, files in os.walk(f"dist/{app_name}"):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, "dist")
                zip.write(file_path, arcname)

def build_onefile(app_name: str, base_opts: list[str]):
    PyInstaller.__main__.run([
        *base_opts,
        "-n", app_name,
        "--onefile"
    ])


def main():
    parser = ArgumentParser(description="Script for building binaries")
    parser.add_argument("--windowed", "-w", action="store_true", help="Compile this program as a windowed application")
    
    parser.add_argument("--onefile", "-f", action="store_true", help="Compile as only one binary executable only")
    parser.add_argument("--onedir", "-d", action="store_true", help="Compile as only standalone directory only")

    args = parser.parse_args()

    app_mode: str = "--windowed" if args.windowed else "--console"
    app_name = "pathmirror"

    opts = [
        "-y",
        "app.py",
        app_mode,
        "--icon=NONE",
        "--distpath", "dist",
        "--optimize=2"
    ]

    if(args.onedir):
        build_onedir(app_name, opts)
    elif(args.onefile):
        build_onefile(app_name, opts)
    else:
        build_onefile(app_name, opts)
        build_onedir(app_name, opts)


if __name__ == "__main__":
    main()