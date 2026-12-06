#!/usr/bin/env python3
"""News Image 5 Dec 2026, Lead slot 2 - entrypoint.

Plain standard-library loader: copies the bundled entry.png into the
output directory the grader names ($MAKEFUN_OUTPUT_DIR, default
/output). No third-party imports, no network, deterministic: every run
writes the exact same bytes. The picture itself is drawn by render.py
at build time; render.py and its assets stay in the repo so the entry
can be reproduced and audited.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, "entry.png")
    if os.path.abspath(target) != os.path.abspath(SOURCE):
        shutil.copyfile(SOURCE, target)
    print("entry.png ->", target)


if __name__ == "__main__":
    main()
