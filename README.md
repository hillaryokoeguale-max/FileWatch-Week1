# FileWatch: File Integrity Checker (Week 1)

A Python script that calculates SHA-256 cryptographic hashes for files in a folder to verify file integrity and detect unauthorized modifications.

## Legal & Ethical Disclaimer
Scanning or attacking systems you do not own or have written permission to test is illegal. This tool only monitors my own local `test_folder`.

## How It Works
- Opens files in binary mode (`rb`) and reads in 4096-byte chunks so any file type or size can be hashed safely.
- Generates a unique SHA-256 hash per file; even a single-character edit produces a completely different hash.
- Handles missing or unreadable files without crashing.