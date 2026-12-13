#!/usr/bin/env python3
"""Import original SOMNIA evidence without rerunning or rewriting history.
Run from repository root: python <this-file> c|bb /path/to/original.zip
The target branch must already contain the original pinned manifest.
"""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

TARGETS = {
    "c": ("nights/2026/12/2026-12-10-ex0006c/evidence", 12),
    "bb": ("nights/2026/12/2026-12-09-ex0006bb/evidence", 15),
}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("night", choices=TARGETS)
    p.add_argument("archive", type=Path)
    args = p.parse_args()
    relative, expected = TARGETS[args.night]
    dest = Path(relative)
    manifest = (dest / "MANIFEST.sha256").read_bytes()
    entries = {}
    for line in manifest.decode("ascii").splitlines():
        digest, name = line.split("  ", 1)
        if len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest):
            raise ValueError("Invalid SHA256")
        if PurePosixPath(name).name != name or name in (".", "..") or name in entries:
            raise ValueError("Unsafe or duplicate manifest member")
        entries[name] = digest
    if len(entries) != expected:
        raise ValueError("Unexpected manifest count")
    payloads = {}
    with ZipFile(args.archive) as z:
        candidates = [n for n in z.namelist() if PurePosixPath(n).name == "MANIFEST.sha256"]
        if len(candidates) != 1 or z.read(candidates[0]) != manifest:
            raise ValueError("Original manifest mismatch")
        prefix = PurePosixPath(candidates[0]).parent
        for name, digest in entries.items():
            member = str(prefix / name)
            if z.namelist().count(member) != 1:
                raise ValueError("Missing or duplicate member: " + name)
            data = z.read(member)
            if hashlib.sha256(data).hexdigest() != digest:
                raise ValueError("Archive checksum mismatch: " + name)
            payloads[name] = data
    # All inputs and all existing destinations checked before any write.
    for ancestor in [dest, *dest.parents]:
        if ancestor.is_symlink():
            raise ValueError("Symlink destination: " + str(ancestor))
    for name, data in payloads.items():
        path = dest / name
        if path.is_symlink() or (path.exists() and path.read_bytes() != data):
            raise ValueError("Refusing to overwrite different file: " + name)
    added = 0
    for name, data in payloads.items():
        path = dest / name
        if not path.exists():
            with path.open("xb") as f:
                f.write(data)
            added += 1
    for name, digest in entries.items():
        if hashlib.sha256((dest / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Destination checksum mismatch: " + name)
    print(f"{expected}/{expected} SHA256 PASS; {added} files added; no files overwritten.")
    print("Inspect and stage the evidence directory with git; no commits made.")

if __name__ == "__main__":
    main()
