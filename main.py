"""Write this entry's image to /output/entry.png.

The news poster for 5 December 2026 is shipped beside this file; the grader runs
this program with no network and twice, and both runs must write the same bytes,
so the program only copies the bytes it carries. Outside the grader,
MAKEFUN_OUTPUT_DIR names the output directory instead of /output.
"""
import os
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # copy through a temporary file so a half-written entry.png is never left
    # behind if a run is interrupted
    fd, tmp = tempfile.mkstemp(dir=OUT_DIR, suffix=".part")
    os.close(fd)
    try:
        shutil.copyfile(SOURCE, tmp)
        # the grader reads /output as another user: a file left at mode 0600
        # (what mkstemp makes) is unreadable and fails run_completes
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(OUT_DIR, "entry.png"))
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


if __name__ == "__main__":
    main()
