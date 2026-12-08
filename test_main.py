import json
from main import compare_snapshots, save_baseline, scan_folder


def test_no_changes(tmp_path):
    (tmp_path / "a.txt").write_text("hello", encoding="utf-8")
    baseline = scan_folder(tmp_path)
    current = scan_folder(tmp_path)
    added, modified, deleted = compare_snapshots(baseline, current)
    assert added == []
    assert modified == []
    assert deleted == []


def test_added_file(tmp_path):
    (tmp_path / "a.txt").write_text("hello", encoding="utf-8")
    baseline = scan_folder(tmp_path)
    (tmp_path / "b.txt").write_text("new file", encoding="utf-8")
    current = scan_folder(tmp_path)
    added, modified, deleted = compare_snapshots(baseline, current)
    assert added == ["b.txt"]
    assert modified == []
    assert deleted == []


def test_modified_file(tmp_path):
    file_a = tmp_path / "a.txt"
    file_a.write_text("hello", encoding="utf-8")
    baseline = scan_folder(tmp_path)
    file_a.write_text("Hello", encoding="utf-8")
    current = scan_folder(tmp_path)
    added, modified, deleted = compare_snapshots(baseline, current)
    assert added == []
    assert modified == ["a.txt"]
    assert deleted == []


def test_deleted_file(tmp_path):
    file_a = tmp_path / "a.txt"
    file_a.write_text("hello", encoding="utf-8")
    baseline = scan_folder(tmp_path)
    file_a.unlink()
    current = scan_folder(tmp_path)
    added, modified, deleted = compare_snapshots(baseline, current)
    assert added == []
    assert modified == []
    assert deleted == ["a.txt"]


def test_subfolder_and_baseline_json(tmp_path):
    sub = tmp_path / "nested"
    sub.mkdir()
    (sub / "secret.txt").write_text("top secret", encoding="utf-8")
    baseline_file = tmp_path / "baseline.json"

    save_baseline(tmp_path, baseline_file)
    saved = json.loads(baseline_file.read_text(encoding="utf-8"))
    assert "nested/secret.txt" in saved