"""Write this entry's image to /output/entry.png.

The news poster for 5 December 2026 is shipped beside this file; the grader runs
this program with no network, so the program only copies the bytes it carries.
Outside the grader, MAKEFUN_OUTPUT_DIR names the output directory instead.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(OUT_DIR, "entry.png"))
