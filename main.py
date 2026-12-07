"""Entrypoint for 'Astral Age Sprint: One Minute of Star Magic'.

Copies the pre-rendered 8-still sheet (keyframes.jpg) to the output
directory as entry.png and prints that path. The sheet itself is made
from video.mp4 with the exact commands in the kit's RULES.txt; this
program only hands it in. Standard library only.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = os.path.join(HERE, "keyframes.jpg")
# Gate cap for /output/entry.png (RULES.txt): 1 MiB.
MAX_BYTES = 1_048_576


def resolve_paths():
    """Return (sheet_path, output_path) for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return SHEET, os.path.join(out_dir, "entry.png")


def check_sheet(path):
    """Refuse to hand in a sheet the gate would reject on size."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"keyframes.jpg is {size} bytes, over the 1 MiB gate")
    return size


def main():
    sheet, out = resolve_paths()
    check_sheet(sheet)
    shutil.copyfile(sheet, out)
    print(out)


if __name__ == "__main__":
    main()
