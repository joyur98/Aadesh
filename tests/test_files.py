import pytest

import config
from tools import files


@pytest.fixture
def desktop(tmp_path, monkeypatch):
    folder = tmp_path / "Desktop"
    folder.mkdir()
    monkeypatch.setattr(config, "FOLDERS", {"desktop": folder})
    return folder


def test_create_and_search(desktop):
    files.create_file("desktop", "dsa_assignment.txt")
    assert "dsa_assignment.txt" in files.search_files("dsa assignment")


def test_outside_folder_is_refused(desktop):
    with pytest.raises(ValueError):
        files.open_file(str(desktop.parent / "secret.txt"))


def test_path_tricks_are_refused(desktop):
    with pytest.raises(ValueError):
        files.create_folder("desktop", "../outside")


def test_rename_cannot_change_type(desktop):
    (desktop / "a.txt").touch()
    files.rename_file(str(desktop / "a.txt"), "a.bat")
    assert (desktop / "a.txt").exists()


def test_rename_never_overwrites(desktop):
    (desktop / "a.txt").write_text("a")
    (desktop / "b.txt").write_text("b")
    files.rename_file(str(desktop / "a.txt"), "b.txt")
    assert (desktop / "b.txt").read_text() == "b"
