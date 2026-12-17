
import json

from utils.storage import load_data, save_data


def test_save_and_load(tmp_path, monkeypatch):
    file_path = tmp_path / "data.json"
    monkeypatch.setattr("utils.storage.DATA_FILE", str(file_path))

    data = {
        "users": [],
        "projects": [],
        "tasks": []
    }

    save_data(data)

    with open(file_path, "r") as file:
        saved_data = json.load(file)

    assert saved_data == data
    assert load_data() == data


def test_load_missing_file(tmp_path, monkeypatch):
    file_path = tmp_path / "missing.json"
    monkeypatch.setattr("utils.storage.DATA_FILE", str(file_path))

    data = load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_load_invalid_json(tmp_path, monkeypatch):
    file_path = tmp_path / "invalid.json"
    monkeypatch.setattr("utils.storage.DATA_FILE", str(file_path))

    file_path.write_text("invalid json")

    data = load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }

