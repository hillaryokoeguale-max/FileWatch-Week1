import hashlib
import json
import os
import sys
from pathlib import Path

BASELINE_FILE = "baseline.json"
DEFAULT_FOLDER = "test_folder"


def hash_file(filepath):
    """Calculate the SHA-256 hash of a file in 4096-byte chunks."""
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()


def scan_folder(folder_path):
    """Walk the folder (including subfolders) and map relative paths to SHA-256 hashes."""
    base = Path(folder_path)
    snapshot = {}
    for root, _, files in os.walk(base):
        for filename in sorted(files):
            full_path = Path(root) / filename
            rel_path = full_path.relative_to(base).as_posix()
            snapshot[rel_path] = hash_file(full_path)
    return snapshot


def save_baseline(folder_path=DEFAULT_FOLDER, baseline_path=BASELINE_FILE):
    """Save the initial folder snapshot to baseline.json."""
    snapshot = scan_folder(folder_path)
    with open(baseline_path, "w", encoding="utf-8") as f:
        json.dump(snapshot, f, indent=2)
    print(f"Baseline saved to {baseline_path} ({len(snapshot)} files tracked).")


def compare_snapshots(baseline, current):
    """Compare baseline and current snapshots using sets and return added, modified, deleted."""
    baseline_keys = set(baseline.keys())
    current_keys = set(current.keys())

    added = sorted(current_keys - baseline_keys)
    deleted = sorted(baseline_keys - current_keys)
    modified = sorted(
        path for path in (baseline_keys & current_keys)
        if baseline[path] != current[path]
    )
    return added, modified, deleted


def check_integrity(folder_path=DEFAULT_FOLDER, baseline_path=BASELINE_FILE):
    """Compare current folder state against baseline.json and print the change report."""
    if not os.path.exists(baseline_path):
        print(f"Error: {baseline_path} not found. Run 'python main.py baseline' first.")
        return

    with open(baseline_path, "r", encoding="utf-8") as f:
        baseline = json.load(f)

    current = scan_folder(folder_path)
    added, modified, deleted = compare_snapshots(baseline, current)

    if not added and not modified and not deleted:
        print("No changes detected. All files match the baseline.")
        return

    print("=== File Integrity Change Report ===")
    print(f"Added ({len(added)}):")
    for item in added:
        print(f"  + {item}")

    print(f"Modified ({len(modified)}):")
    for item in modified:
        print(f"  ~ {item}")

    print(f"Deleted ({len(deleted)}):")
    for item in deleted:
        print(f"  - {item}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py [baseline|check] [optional_folder]")
        sys.exit(1)

    command = sys.argv[1].lower()
    target_folder = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_FOLDER

    if command == "baseline":
        save_baseline(target_folder)
    elif command == "check":
        check_integrity(target_folder)
    else:
        print(f"Unknown command '{command}'. Use 'baseline' or 'check'.")