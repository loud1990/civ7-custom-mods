#!/usr/bin/env python3
"""Validate Civ VII mod template folders.

Checks, for each mod folder (a directory containing exactly one ``*.modinfo`` file):

1. Every XML file (``.modinfo`` and all ``.xml``) is well-formed.
2. The modinfo ``id`` matches the modinfo filename stem.
3. Every ``<Item>`` path referenced by the modinfo's Actions exists on disk.
4. Every ``<LocalizedText><File>`` path exists.
5. Referenced ``.js`` files (UIScripts) exist (they aren't XML, so only existence is checked).

This is a structural linter, not a schema validator: it cannot confirm that table/column names are
correct for the live game (see each template's README for verification tiers). It catches the #1
real-world failure cause: malformed XML and broken file references in the modinfo.

Usage:
    python scripts/validate_templates.py                # validate every folder under templates/
    python scripts/validate_templates.py path/to/mod    # validate specific folder(s)
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = REPO_ROOT / "templates"


# ModInfo / GameEffects use default namespaces; strip them for simple tag matching.
def _localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def find_mod_folders(roots: list[Path]) -> list[Path]:
    folders: list[Path] = []
    for root in roots:
        if not root.exists():
            continue
        if list(root.glob("*.modinfo")):
            folders.append(root)
        for modinfo in root.rglob("*.modinfo"):
            folders.append(modinfo.parent)
    # de-dup, stable order
    seen: set[Path] = set()
    unique: list[Path] = []
    for f in folders:
        if f not in seen:
            seen.add(f)
            unique.append(f)
    return sorted(unique)


def check_xml_wellformed(path: Path, errors: list[str]) -> ET.Element | None:
    try:
        return ET.parse(path).getroot()
    except ET.ParseError as exc:
        errors.append(f"  [XML] {path.relative_to(REPO_ROOT)}: malformed XML: {exc}")
        return None


def validate_folder(folder: Path, errors: list[str], warnings: list[str]) -> None:
    rel = folder.relative_to(REPO_ROOT)
    modinfos = list(folder.glob("*.modinfo"))
    if len(modinfos) != 1:
        errors.append(f"  [MOD] {rel}: expected exactly one .modinfo, found {len(modinfos)}")
        return
    modinfo = modinfos[0]

    # 1. all XML well-formed
    for xml_file in [modinfo, *folder.rglob("*.xml")]:
        check_xml_wellformed(xml_file, errors)

    root = check_xml_wellformed(modinfo, errors)
    if root is None:
        return

    # 2. id matches filename stem
    mod_id = root.attrib.get("id", "")
    if mod_id != modinfo.stem:
        errors.append(f"  [MOD] {rel}: modinfo id={mod_id!r} != filename stem {modinfo.stem!r}")

    # 3/4/5. referenced files exist
    referenced: list[str] = []
    for elem in root.iter():
        name = _localname(elem.tag)
        if name in {"Item", "File"} and (elem.text or "").strip():
            referenced.append(elem.text.strip())

    for item in referenced:
        target = folder / item
        if not target.exists():
            errors.append(f"  [REF] {rel}: referenced file missing: {item}")


def main(argv: list[str]) -> int:
    if argv:
        roots = [Path(a).resolve() for a in argv]
    else:
        roots = sorted(p for p in TEMPLATES_DIR.iterdir() if p.is_dir())

    folders = find_mod_folders(roots)
    if not folders:
        print("No mod folders (with a .modinfo) found.")
        return 1

    total_errors: list[str] = []
    total_warnings: list[str] = []
    for folder in folders:
        errors: list[str] = []
        warnings: list[str] = []
        validate_folder(folder, errors, warnings)
        status = "OK" if not errors else "FAIL"
        print(f"[{status}] {folder.relative_to(REPO_ROOT)}")
        for line in errors:
            print(line)
        for line in warnings:
            print(line)
        total_errors.extend(errors)
        total_warnings.extend(warnings)

    print()
    print(
        f"Validated {len(folders)} mod folder(s): "
        f"{len(total_errors)} error(s), {len(total_warnings)} warning(s)."
    )
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
