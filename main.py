"""Patiently Melting for Coffee.

Writes the original square picture bundled with this repository to
/output/entry.png, where the make.fun picture judge reads it.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"bundled picture missing: {source}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    if os.path.getsize("/output/entry.png") != os.path.getsize(source):
        raise OSError("copied picture does not match the bundled original")


if __name__ == "__main__":
    main()
