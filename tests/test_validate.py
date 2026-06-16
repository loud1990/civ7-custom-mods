"""Tests for the structural validator (scripts/validate_templates.py)."""

import validate_templates as vt


def _write(folder, name, content):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(content, encoding="utf-8")


def test_detects_missing_reference(tmp_path, monkeypatch):
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)
    mod = tmp_path / "bad"
    _write(
        mod,
        "bad.modinfo",
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<Mod id="bad" version="1" xmlns="ModInfo">\n'
        '  <ActionGroups><ActionGroup id="g" scope="game" criteria="always">\n'
        "  <Actions><UpdateDatabase><Item>data/missing.xml</Item></UpdateDatabase></Actions>\n"
        "  </ActionGroup></ActionGroups>\n"
        "</Mod>\n",
    )
    errors: list[str] = []
    vt.validate_folder(mod, errors, [])
    assert any("missing.xml" in e for e in errors)


def test_detects_id_filename_mismatch(tmp_path, monkeypatch):
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)
    mod = tmp_path / "x"
    _write(
        mod,
        "wrongname.modinfo",
        '<?xml version="1.0" encoding="utf-8"?>\n<Mod id="different" version="1" xmlns="ModInfo"></Mod>\n',
    )
    errors: list[str] = []
    vt.validate_folder(mod, errors, [])
    assert any("filename stem" in e for e in errors)


def test_detects_malformed_xml(tmp_path, monkeypatch):
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)
    mod = tmp_path / "y"
    _write(mod, "y.modinfo", '<Mod id="y" xmlns="ModInfo"><unclosed></Mod>')
    errors: list[str] = []
    vt.validate_folder(mod, errors, [])
    assert any("malformed" in e for e in errors)


def test_clean_mod_passes(tmp_path, monkeypatch):
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)
    mod = tmp_path / "good"
    _write(
        mod,
        "good.modinfo",
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<Mod id="good" version="1" xmlns="ModInfo">\n'
        '  <ActionGroups><ActionGroup id="g" scope="game" criteria="always">\n'
        "  <Actions><UpdateText><Item>text.xml</Item></UpdateText></Actions>\n"
        "  </ActionGroup></ActionGroups>\n"
        "</Mod>\n",
    )
    _write(mod, "text.xml", "<Database/>\n")
    errors: list[str] = []
    vt.validate_folder(mod, errors, [])
    assert not errors


def test_find_mod_folders_discovers_nested(tmp_path):
    (tmp_path / "a" / "sub").mkdir(parents=True)
    (tmp_path / "a" / "sub" / "m.modinfo").write_text('<Mod id="m" xmlns="ModInfo"/>')
    found = vt.find_mod_folders([tmp_path])
    assert (tmp_path / "a" / "sub") in found
