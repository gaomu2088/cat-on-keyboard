"""Write the cat-on-keyboard picture to the output directory.

The entry image ships next to this script as entry.png (1024x1024).
Running the script copies it to /output/entry.png, or to
$OUTPUT_DIR/entry.png when OUTPUT_DIR is set.
"""

import os
import shutil


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
