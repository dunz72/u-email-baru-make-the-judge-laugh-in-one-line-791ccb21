"""Copy the one-liner from entry.txt to the grader's output directory.

Stdlib only: the grader image has no third-party libraries, so this
program uses nothing but the Python standard library. It copies
entry.txt byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt and verifies
the copy with SHA-256 before it exits.
"""

import hashlib
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        src_bytes = f.read()
    # The sealed scorer only judges UTF-8 text of 1 to 200 characters
    # that is not only white space, so refuse an entry that fails its
    # gate instead of shipping a line the judge will never see.
    text = src_bytes.decode("utf-8")
    if not 1 <= len(text) <= 200 or not text.strip():
        print("entry.txt must be 1 to 200 non-blank characters", file=sys.stderr)
        return 1
    with open(dst, "rb") as f:
        dst_bytes = f.read()
    if src_bytes != dst_bytes:
        print("copy mismatch: output differs from entry.txt", file=sys.stderr)
        return 1
    digest = hashlib.sha256(dst_bytes).hexdigest()
    print(f"copied {len(dst_bytes)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
