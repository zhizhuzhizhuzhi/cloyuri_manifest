#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check Cloyuri pins and the optional external input inventory."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def checked_path(value):
    path = Path(value)
    if not value or path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Invalid source path {value!r}")
    return path


def verify_pins(remote):
    projects = read("projects.json")
    manifest = ET.parse(ROOT / "default.xml")
    pins = {}
    for node in manifest.findall("project"):
        if node.get("remote") != "cloyuri-public":
            continue
        path = node.attrib["path"]
        if path in pins:
            raise ValueError(f"Duplicate project {path}")
        pins[path] = node

    for item in projects:
        path = item["path"]
        checked_path(path)
        node = pins.pop(path)
        sha = item["revision"]
        if (node.get("name") != item["repository"] or node.get("revision") != sha
                or len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha)):
            raise ValueError(f"Incorrect pin for {path}")
        if remote:
            result = subprocess.check_output(
                ["git", "ls-remote", "--exit-code", item["url"], node.attrib["upstream"]],
                text=True, timeout=90)
            if result.split()[0] != sha:
                raise ValueError(f"Remote branch differs from pin for {path}")
    if pins:
        raise ValueError(f"Projects missing from projects.json {sorted(pins)}")
    print(f"Verified {len(projects)} Cloyuri project pins")


def verify_inputs(checkout):
    issues = []
    count = 0
    seen = set()
    for project in read("external-prebuilts.json"):
        parent = checked_path(project["path"])
        for entry in project["excluded_files"]:
            path = parent / checked_path(entry["path"])
            if path in seen:
                raise ValueError(f"Duplicate inventory entry {path}")
            seen.add(path)
            if checkout is None or not entry.get("sha256"):
                continue
            source = checkout / path
            if not (checkout / parent).is_dir():
                continue
            count += 1
            if not source.is_file():
                issues.append(f"Missing {path}")
                continue
            with source.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            if digest != entry["sha256"]:
                issues.append(f"Digest mismatch {path}")
    if issues:
        raise ValueError("\n".join(issues))
    print(f"Checked {len(seen)} inventory paths and {count} file digests")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remote", action="store_true", help="also check branch heads")
    parser.add_argument("--checkout", type=Path, help="check SHA-256 inputs in present trees")
    args = parser.parse_args()
    verify_pins(args.remote)
    verify_inputs(args.checkout)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
