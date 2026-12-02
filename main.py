"""Cutest Kitten Picture Showdown — entry program.

Writes the single AI-generated kitten picture shipped in this repo
(entry.png) to /output/entry.png, exactly as the competition requires.

Deterministic: no network, no randomness, no clock. Every run writes
the identical bytes (the shipped entry.png, copied verbatim), and the
run verifies the copy byte-for-byte before reporting success.
"""

import hashlib
import os
import shutil
import sys

# The kitten picture shipped with this entry (AI-generated, 768x768 PNG,
# 884,516 bytes — inside the gate caps of 1 MiB and 1024x1024 px).
SOURCE_IMAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# The grader runs the program in a sandbox where the output directory is
# /output. OUTPUT_DIR exists only so the entry can be verified locally
# without root-owned /output; it defaults to /output.
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

# A real PNG starts with this 8-byte signature; checking it catches a
# truncated or corrupted source image before the gate ever sees it.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not os.path.isfile(SOURCE_IMAGE):
        print(f"missing source image: {SOURCE_IMAGE}", file=sys.stderr)
        return 1
    with open(SOURCE_IMAGE, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            print("source image is not a valid PNG", file=sys.stderr)
            return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_PATH)
    if _sha256(SOURCE_IMAGE) != _sha256(OUTPUT_PATH):
        print("output does not match the source image", file=sys.stderr)
        return 1
    size = os.path.getsize(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({size} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
