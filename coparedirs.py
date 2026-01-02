import os
import pathlib
import sys


def compare_dirs(dir1, dir2) -> None:
    # List top-level entries
    entries1 = set(os.listdir(dir1))
    entries2 = set(os.listdir(dir2))

    # Separate dirs and files
    dirs1 = {e for e in entries1 if pathlib.Path(os.path.join(dir1, e)).is_dir()}
    dirs2 = {e for e in entries2 if pathlib.Path(os.path.join(dir2, e)).is_dir()}
    files1 = {e for e in entries1 if pathlib.Path(os.path.join(dir1, e)).is_file()}
    files2 = {e for e in entries2 if pathlib.Path(os.path.join(dir2, e)).is_file()}

    print('Directories only in first:', dirs1 - dirs2)
    print('Directories only in second:', dirs2 - dirs1)
    print('Directories common in both:', dirs1 & dirs2)
    print()
    print('Files only in first:', files1 - files2)
    print('Files only in second:', files2 - files1)
    print('Files common in both:', files1 & files2)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f'Usage: python {sys.argv[0]} <dir1> <dir2>')
        sys.exit(1)

    dir1, dir2 = sys.argv[1], sys.argv[2]

    if not pathlib.Path(dir1).is_dir() or not pathlib.Path(dir2).is_dir():
        print('Both arguments must be valid directories.')
        sys.exit(1)

    compare_dirs(dir1, dir2)
