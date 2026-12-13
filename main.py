"""The Cat Is Innocent — make.fun entry program.

Writes the entry image (entry.jpg, shipped beside this file) to
/output/entry.png, where the competition gate reads it. The gate
accepts a whole PNG or JPEG of at most 1 MiB and 1024x1024 pixels;
entry.jpg is a 1024x1024 JPEG, so the bytes go out unchanged.
"""

import os
import sys

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    with open(src, "rb") as f:
        data = f.read()
    # Refuse to hand the gate anything it would reject: the shipped
    # image must be a JPEG (FF D8 FF) within the size cap.
    if data[:3] != b"\xff\xd8\xff":
        sys.exit("entry.jpg is not a JPEG")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.jpg is {len(data)} bytes, over the {MAX_BYTES} cap")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)
    print(f"wrote entry.png: {len(data)} bytes (JPEG, 1024x1024)")


if __name__ == "__main__":
    main()
