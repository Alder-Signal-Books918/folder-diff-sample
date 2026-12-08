"""Report differences in relative file paths and sizes between two folders."""

import argparse
import json
import os
from pathlib import Path


def raise_scan_error(error):
    raise error


def file_sizes(root):
    sizes = {}
    if not root.is_dir():
        raise NotADirectoryError(root)

    for directory, _, files in os.walk(root, followlinks=False, onerror=raise_scan_error):
        for filename in files:
            path = Path(directory) / filename
            if path.is_symlink() or not path.is_file():
                continue
            sizes[path.relative_to(root).as_posix()] = path.stat().st_size
    return sizes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("copy", type=Path)
    args = parser.parse_args()
    try:
        source = file_sizes(args.source)
        copy = file_sizes(args.copy)
    except OSError as error:
        parser.exit(2, f"Cannot compare folders: {error}\n")

    differences = {
        "source_only": sorted(source.keys() - copy.keys()),
        "copy_only": sorted(copy.keys() - source.keys()),
        "size_changed": {
            name: {"source_bytes": source[name], "copy_bytes": copy[name]}
            for name in sorted(source.keys() & copy.keys())
            if source[name] != copy[name]
        },
    }
    print(json.dumps(differences, indent=2))
    return int(any(differences.values()))


if __name__ == "__main__":
    raise SystemExit(main())
