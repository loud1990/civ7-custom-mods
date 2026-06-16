"""Tests for the mod generator (scripts/generate_mods.py)."""

import xml.etree.ElementTree as ET

import generate_mods as gm
import pytest
import validate_templates as vt

EXPECTED_TYPES = {
    "memento",
    "wonder",
    "new-building",
    "unique-building",
    "new-unit",
    "unique-unit",
    "leader",
    "civilization",
    "policy-tradition",
    "tech",
    "civic",
    "crisis",
    "ui-mod",
    "improvement",
    "resource",
    "religion",
    "promotion",
}


def test_helpers_slugify():
    assert gm.slugify("The Great Lighthouse!") == "the-great-lighthouse"
    assert gm.slugify("Chu-Ko-Nu") == "chu-ko-nu"
    assert gm.slugify("  Spaced  Name  ") == "spaced-name"


def test_helpers_upper_id():
    assert gm.upper_id("Chu-Ko-Nu") == "CHU_KO_NU"
    assert gm.upper_id("Statue of Zeus") == "STATUE_OF_ZEUS"


def test_helpers_esc():
    assert gm.esc("a & b < c > d") == "a &amp; b &lt; c &gt; d"


def test_builders_cover_all_types():
    assert set(gm.BUILDERS) == EXPECTED_TYPES


def test_load_specs_ten_per_type():
    specs = gm.load_specs()
    assert set(specs) == EXPECTED_TYPES
    for mtype, items in specs.items():
        assert len(items) == 10, f"{mtype} has {len(items)} specs (expected 10)"


def test_text_db_escapes_specials():
    xml = gm.text_db([("LOC_X", "Tom & Jerry")])
    assert "&amp;" in xml
    ET.fromstring(xml)  # well-formed


@pytest.mark.parametrize("mtype", sorted(EXPECTED_TYPES))
def test_generate_one_per_type_validates(mtype, tmp_path, monkeypatch):
    """Each type's first spec renders a folder that is well-formed and passes the validator."""
    monkeypatch.setattr(gm, "OUT_ROOT", tmp_path)
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)

    spec = gm.load_specs()[mtype][0]
    gm.BUILDERS[mtype](spec)

    folders = vt.find_mod_folders([tmp_path])
    assert folders, f"no mod folder produced for {mtype}"

    for folder in folders:
        errors: list[str] = []
        vt.validate_folder(folder, errors, [])
        assert not errors, f"{mtype}: {errors}"

        assert list(folder.glob("*.modinfo")), f"{mtype}: missing .modinfo"
        for xml_file in folder.rglob("*.xml"):
            ET.parse(xml_file)
        for modinfo in folder.glob("*.modinfo"):
            ET.parse(modinfo)


def test_generate_all_specs_for_a_type(tmp_path, monkeypatch):
    """Generating every wonder spec yields 10 valid folders."""
    monkeypatch.setattr(gm, "OUT_ROOT", tmp_path)
    monkeypatch.setattr(vt, "REPO_ROOT", tmp_path)

    for spec in gm.load_specs()["wonder"]:
        gm.BUILDERS["wonder"](spec)

    folders = vt.find_mod_folders([tmp_path])
    assert len(folders) == 10
    for folder in folders:
        errors: list[str] = []
        vt.validate_folder(folder, errors, [])
        assert not errors, errors
