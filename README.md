# FileWatch: File Integrity Monitor (Week 1 & Week 2)

A Python script that calculates SHA-256 cryptographic hashes for files in a folder (including subfolders), saves baseline snapshots, and detects added, modified, or deleted files.

## Legal & Ethical Disclaimer
Scanning or attacking systems you do not own or have written permission to test is illegal. This tool only monitors my own local `test_folder`.

## How It Works
- **SHA-256 Hashing:** Opens files in binary mode (`rb`) and reads in 4096-byte chunks so any file type or size can be hashed safely.
- **Recursive Folder Scanning:** Walks target directories and nested subfolders using `os.walk` and `pathlib`, storing relative paths.
- **Baseline Snapshots (`baseline`):** Saves initial file path-to-hash mappings to `baseline.json`.
- **Change Detection (`check`):** Compares current directory state against `baseline.json` using set operations to detect **added**, **modified**, and **deleted** files.
- **Automated Testing:** Includes 5 `pytest` unit tests using `tmp_path` fixtures.

## Usage
```bash
# Save a baseline snapshot of test_folder
python main.py baseline

# Check test_folder for added, modified, or deleted files
python main.py check

# Run the automated test suite
python -m pytest
```