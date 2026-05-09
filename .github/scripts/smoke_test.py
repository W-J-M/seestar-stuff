#!/usr/bin/env python3
"""Simple smoke test used by CI to validate core logic without the GUI."""
import tempfile
import os
import shutil
import sys

from seestar_prep_tool.seestar_folder_prep_tool import find_subfolders, organize_files


def main():
    tmp = tempfile.mkdtemp()
    try:
        sub = os.path.join(tmp, "example_sub")
        os.makedirs(sub)
        # create files
        open(os.path.join(sub, "one.fit"), "w").close()
        open(os.path.join(sub, "two.jpg"), "w").close()
        open(os.path.join(sub, "three_thn.jpg"), "w").close()

        subs = find_subfolders(tmp)
        if not subs:
            print("find_subfolders failed", file=sys.stderr)
            sys.exit(2)

        moved_fit, moved_jpg, deleted_thn, lights_folder, jpegs_folder = organize_files(sub)
        if not (moved_fit == 1 and moved_jpg == 1 and deleted_thn == 1):
            print("organize_files behavior unexpected", file=sys.stderr)
            sys.exit(3)

        print("Smoke test passed")
    finally:
        shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
