#!/usr/bin/env python3
"""Generate full Civ VII mod folders from curated specs.

Self-contained (stdlib only). Each spec entry renders a complete, copy-ready mod folder under
``generated/<type>/<slug>/`` whose structure mirrors the validated templates in ``templates/`` and
worked mods in ``examples/`` — so the output passes ``scripts/validate_templates.py``.

The specs recreate fan-favorite content from earlier Civilization games (Civ IV / V / VI) that is
missing from Civ VII's base game. Effects that have no confirmed Civ VII implementation are
substituted with the nearest verified flat-yield effect (same policy as the leader-mods project);
see each type's verification tier in ../CLAUDE.md.

Usage:
    python scripts/generate_mods.py            # generate everything into generated/
    python scripts/generate_mods.py wonder     # only the given type(s)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = REPO_ROOT / "generated"

AUTHOR = "Lou DiLuzio"


# --------------------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------------------
def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def upper_id(name: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").upper()
    return s


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not content.endswith("\n"):
        content += "\n"
    path.write_text(content, encoding="utf-8")


def modinfo(mod_id: str, name_tag: str, desc_tag: str, groups: list[dict]) -> str:
    """Render a .modinfo. ``groups`` items: {id, scope, criteria, actions:[(tag,[items])]}."""
    used_criteria = sorted({g["criteria"] for g in groups})
    crit_xml = {
        "always": '\t\t<Criteria id="always">\n\t\t\t<AlwaysMet></AlwaysMet>\n\t\t</Criteria>',
        "antiquity-age": '\t\t<Criteria id="antiquity-age">\n\t\t\t<AgeInUse>AGE_ANTIQUITY</AgeInUse>\n\t\t</Criteria>',
        "exploration-age": '\t\t<Criteria id="exploration-age">\n\t\t\t<AgeInUse>AGE_EXPLORATION</AgeInUse>\n\t\t</Criteria>',
        "modern-age": '\t\t<Criteria id="modern-age">\n\t\t\t<AgeInUse>AGE_MODERN</AgeInUse>\n\t\t</Criteria>',
    }
    criteria_block = "\n".join(crit_xml[c] for c in used_criteria)

    group_blocks = []
    for g in groups:
        action_blocks = []
        for tag, items in g["actions"]:
            item_lines = "\n".join(f"\t\t\t\t\t<Item>{i}</Item>" for i in items)
            action_blocks.append(f"\t\t\t\t<{tag}>\n{item_lines}\n\t\t\t\t</{tag}>")
        actions = "\n".join(action_blocks)
        group_blocks.append(
            f'\t\t<ActionGroup id="{g["id"]}" scope="{g["scope"]}" criteria="{g["criteria"]}">\n'
            f"\t\t\t<Actions>\n{actions}\n\t\t\t</Actions>\n"
            f"\t\t</ActionGroup>"
        )
    groups_xml = "\n".join(group_blocks)

    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        f'<Mod id="{mod_id}" version="1" xmlns="ModInfo">\n'
        "\t<Properties>\n"
        f"\t\t<Name>{name_tag}</Name>\n"
        f"\t\t<Description>{desc_tag}</Description>\n"
        f"\t\t<Authors>{AUTHOR}</Authors>\n"
        "\t\t<Package>MOD</Package>\n"
        "\t</Properties>\n"
        "\t<Dependencies>\n"
        '\t\t<Mod id="base-standard" title="LOC_MODULE_BASE_STANDARD_NAME"/>\n'
        "\t</Dependencies>\n"
        "\t<ActionCriteria>\n"
        f"{criteria_block}\n"
        "\t</ActionCriteria>\n"
        "\t<ActionGroups>\n"
        f"{groups_xml}\n"
        "\t</ActionGroups>\n"
        "\t<LocalizedText>\n"
        "\t\t<File>text/en_us/en_US_Text.xml</File>\n"
        "\t</LocalizedText>\n"
        "</Mod>\n"
    )


def text_db(rows: list[tuple[str, str]]) -> str:
    body = "\n".join(f'\t\t<Row Tag="{tag}"><Text>{esc(val)}</Text></Row>' for tag, val in rows)
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        "<Database>\n\t<EnglishText>\n"
        f"{body}\n"
        "\t</EnglishText>\n</Database>\n"
    )


def yield_modifier(
    mod_id: str,
    collection: str,
    ytype: str,
    amount,
    tooltip: str,
    preview: str | None = None,
    permanent: bool = False,
) -> str:
    perm = ' permanent="true"' if permanent else ""
    preview_line = f'\n\t\t<String context="Preview">{preview}</String>' if preview else ""
    return (
        f'\t<Modifier id="{mod_id}" collection="{collection}" '
        f'effect="EFFECT_CITY_ADJUST_YIELD"{perm}>\n'
        f'\t\t<Argument name="YieldType">{ytype}</Argument>\n'
        f'\t\t<Argument name="Amount">{amount}</Argument>\n'
        f'\t\t<Argument name="Tooltip">{tooltip}</Argument>{preview_line}\n'
        "\t</Modifier>"
    )


def gameeffects(body: str) -> str:
    return f'<?xml version="1.0" encoding="utf-8"?>\n<GameEffects xmlns="GameEffects">\n{body}\n</GameEffects>\n'


# --------------------------------------------------------------------------------------------------
# per-type builders
# --------------------------------------------------------------------------------------------------
def build_memento(s: dict) -> None:
    slug = slugify(s["name"])
    uid = "MEMENTO_" + upper_id(s["name"])
    mod_id = f"lou-memento-{slug}"
    out = OUT_ROOT / "memento" / slug
    name_t, desc_t = f"LOC_MODULE_{uid}_NAME", f"LOC_MODULE_{uid}_DESCRIPTION"
    func_t = f"LOC_{uid}_FUNCTIONAL_DESCRIPTION"

    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "always",
                    "actions": [
                        ("UpdateDatabase", ["data/mementos.xml", "data/mementos-gameeffects.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
                {
                    "id": f"{mod_id}-shell",
                    "scope": "shell",
                    "criteria": "always",
                    "actions": [
                        ("UpdateDatabase", ["config/config.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/mementos.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{uid}" Kind="KIND_MEMENTOS"/>\n\t</Types>\n'
        f'\t<Mementos>\n\t\t<Row MementoType="{uid}" Name="LOC_{uid}_NAME" Tag="{s.get("tag", "Cultural")}" '
        f'Region="Unrestricted" Tier="1" Description="LOC_{uid}_DESCRIPTION" '
        f'FunctionalDescription="{func_t}"/>\n\t</Mementos>\n'
        f'\t<MementoModifiers>\n\t\t<Row MementoType="{uid}" ModifierId="{uid}_MODIFIER"/>\n'
        "\t</MementoModifiers>\n</Database>\n",
    )
    write(
        out / "data/mementos-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{uid}_MODIFIER",
                "COLLECTION_PLAYER_CITIES",
                s["yield"],
                s.get("amount", 1),
                f"LOC_{uid}_NAME",
                preview=func_t,
            )
        ),
    )
    write(
        out / "config/config.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n\t<Mementos>\n'
        f'\t\t<Row Type="{uid}" Name="LOC_{uid}_NAME" Description="LOC_{uid}_DESCRIPTION" '
        f'FunctionalDescription="{func_t}" UnlockTitle="LOC_{uid}_UNLOCK_TITLE"/>\n'
        "\t</Mementos>\n</Database>\n",
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Memento: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{uid}_NAME", s["name"]),
                (f"LOC_{uid}_DESCRIPTION", s["flavor"]),
                (func_t, s["effect_text"]),
                (f"LOC_{uid}_UNLOCK_TITLE", s["name"]),
            ]
        ),
    )


def build_constructible(s: dict, kind: str) -> None:
    """kind in {'wonder','new-building','unique-building'}."""
    slug = slugify(s["name"])
    uid = "BUILDING_" + upper_id(s["name"])
    mod_id = f"lou-{kind}-{slug}"
    out = OUT_ROOT / kind / slug
    cls = "WONDER" if kind == "wonder" else "BUILDING"
    name_t, desc_t = f"LOC_MODULE_{uid}_NAME", f"LOC_MODULE_{uid}_DESCRIPTION"
    age = s.get("age", "AGE_ANTIQUITY")
    crit = {
        "AGE_ANTIQUITY": "antiquity-age",
        "AGE_EXPLORATION": "exploration-age",
        "AGE_MODERN": "modern-age",
    }[age]

    data_files = ["data/constructible.xml", "data/constructible-gameeffects.xml"]
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": crit,
                    "actions": [
                        ("UpdateDatabase", data_files),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )

    replaces = ""
    civ_item = ""
    if kind == "unique-building":
        replaces = (
            f'\t<Constructible_Replaces>\n\t\t<Row ConstructibleType="{uid}" '
            f'ReplacesConstructibleType="{s["replaces"]}"/>\n\t</Constructible_Replaces>\n'
        )
        civ_item = (
            f'\t<CivilizationItems>\n\t\t<Row CivilizationType="{s["civ"]}" '
            f'Type="{uid}" Kind="KIND_CONSTRUCTIBLE"/>\n\t</CivilizationItems>\n'
        )

    write(
        out / "data/constructible.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{uid}" Kind="KIND_CONSTRUCTIBLE"/>\n\t</Types>\n'
        f'\t<Constructibles>\n\t\t<Row ConstructibleType="{uid}" Name="LOC_{uid}_NAME" '
        f'Description="LOC_{uid}_DESCRIPTION" ConstructibleClass="{cls}" Cost="{s["cost"]}" '
        f'Age="{age}" PopulationCost="0"/>\n\t</Constructibles>\n'
        f'\t<Buildings>\n\t\t<Row ConstructibleType="{uid}" PurchaseYield="YIELD_GOLD"/>\n\t</Buildings>\n'
        f'\t<Constructible_YieldChanges>\n\t\t<Row ConstructibleType="{uid}" '
        f'YieldType="{s["yield"]}" YieldChange="{s["here"]}"/>\n\t</Constructible_YieldChanges>\n'
        f'\t<Constructible_ValidDistricts>\n\t\t<Row ConstructibleType="{uid}" '
        f'DistrictType="DISTRICT_URBAN"/>\n\t</Constructible_ValidDistricts>\n'
        f"{replaces}{civ_item}"
        f'\t<ConstructibleModifiers>\n\t\t<Row ConstructibleType="{uid}" '
        f'ModifierId="{uid}_MOD"/>\n\t</ConstructibleModifiers>\n</Database>\n',
    )
    write(
        out / "data/constructible-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{uid}_MOD",
                "COLLECTION_PLAYER_CITIES" if kind == "wonder" else "COLLECTION_OWNER",
                s["yield"],
                s["empire"],
                f"LOC_{uid}_NAME",
                permanent=(kind == "wonder"),
            )
        ),
    )
    rows = [
        (name_t, f"{'Wonder' if kind == 'wonder' else 'Building'}: {s['name']}"),
        (desc_t, s["desc"]),
        (f"LOC_{uid}_NAME", s["name"]),
        (f"LOC_{uid}_DESCRIPTION", s["effect_text"]),
    ]
    write(out / "text/en_us/en_US_Text.xml", text_db(rows))


def build_unit(s: dict, unique: bool) -> None:
    slug = slugify(s["name"])
    uid = "UNIT_" + upper_id(s["name"])
    kind = "unique-unit" if unique else "new-unit"
    mod_id = f"lou-{kind}-{slug}"
    out = OUT_ROOT / kind / slug
    name_t, desc_t = f"LOC_MODULE_{uid}_NAME", f"LOC_MODULE_{uid}_DESCRIPTION"

    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "antiquity-age",
                    "actions": [
                        ("UpdateDatabase", ["data/units.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )

    stats = s.get("stats", 'Combat="25"')
    tag = s.get("class", "UNIT_CLASS_INFANTRY")
    replace_block = ""
    if unique:
        replace_block = (
            f'\t<UnitReplaces>\n\t\t<Row CivUniqueUnitType="{uid}" '
            f'ReplacesUnitType="{s["replaces"]}"/>\n\t</UnitReplaces>\n'
            f'\t<CivilizationItems>\n\t\t<Row CivilizationType="{s["civ"]}" '
            f'Type="{uid}" Kind="KIND_UNIT"/>\n\t</CivilizationItems>\n'
        )
    write(
        out / "data/units.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{uid}" Kind="KIND_UNIT"/>\n\t</Types>\n'
        f'\t<Units>\n\t\t<Row UnitType="{uid}" Name="LOC_{uid}_NAME" Description="LOC_{uid}_DESCRIPTION" '
        f'BaseMoves="{s.get("moves", 2)}" BaseSightRange="2" Domain="{s.get("domain", "DOMAIN_LAND")}" '
        f'FormationClass="{s.get("formation", "FORMATION_CLASS_LAND_COMBAT")}" '
        f'CoreClass="CORE_CLASS_MILITARY" ZoneOfControl="true"/>\n\t</Units>\n'
        f'\t<Unit_Stats>\n\t\t<Row UnitType="{uid}" {stats}/>\n\t</Unit_Stats>\n'
        f'\t<Unit_Costs>\n\t\t<Row UnitType="{uid}" YieldType="YIELD_PRODUCTION" '
        f'Cost="{s.get("cost", 90)}"/>\n\t</Unit_Costs>\n'
        f'\t<TypeTags>\n\t\t<Row Type="{uid}" Tag="{tag}"/>\n\t</TypeTags>\n'
        f"{replace_block}</Database>\n",
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Unit: {s['name']}" + (f" ({s['civ_name']})" if unique else "")),
                (desc_t, s["desc"]),
                (f"LOC_{uid}_NAME", s["name"]),
                (f"LOC_{uid}_DESCRIPTION", s["flavor"]),
            ]
        ),
    )


def build_leader(s: dict) -> None:
    slug = slugify(s["name"])
    lid = "LEADER_" + upper_id(s["name"])
    trait = f"TRAIT_{lid}_ABILITY"
    mod_id = f"lou-leader-{slug}"
    out = OUT_ROOT / "leader" / slug
    name_t, desc_t = f"LOC_MODULE_{lid}_NAME", f"LOC_MODULE_{lid}_DESCRIPTION"
    attr = s.get("attribute", "TRAIT_LEADER_ATTRIBUTE_CULTURAL")
    tag_trait = "TAG_TRAIT_" + attr.replace("TRAIT_LEADER_ATTRIBUTE_", "")

    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "always",
                    "actions": [
                        ("UIScripts", ["ui/game.js"]),
                        (
                            "UpdateDatabase",
                            [
                                "data/leaders.xml",
                                "data/leaders-gameeffects.xml",
                                "data/playercolors.xml",
                            ],
                        ),
                        ("UpdateColors", ["data/playercolors.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
                {
                    "id": f"{mod_id}-shell",
                    "scope": "shell",
                    "criteria": "always",
                    "actions": [
                        ("UIScripts", ["ui/shell.js"]),
                        ("UpdateDatabase", ["config/config.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/leaders.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{lid}" Kind="KIND_LEADER"/>\n'
        f'\t\t<Row Type="{trait}" Kind="KIND_TRAIT"/>\n\t</Types>\n'
        f'\t<Leaders>\n\t\t<Row LeaderType="{lid}" Name="LOC_{lid}_NAME" IsMajorLeader="true" '
        f'AITargetCityPercentage="75" InheritFrom="LEADER_DEFAULT"/>\n\t</Leaders>\n'
        f'\t<LeaderTraits>\n\t\t<Row LeaderType="{lid}" TraitType="{trait}"/>\n'
        f'\t\t<Row LeaderType="{lid}" TraitType="{attr}"/>\n\t</LeaderTraits>\n'
        f'\t<Traits>\n\t\t<Row TraitType="{trait}" InternalOnly="true" Name="LOC_{trait}_NAME" '
        f'Description="LOC_{trait}_DESCRIPTION"/>\n\t</Traits>\n'
        f'\t<TraitModifiers>\n\t\t<Row TraitType="{trait}" ModifierId="{lid}_ABILITY_MOD"/>\n'
        "\t</TraitModifiers>\n"
        f'\t<TypeQuotes>\n\t\t<Row Type="{lid}" Quote="LOC_MAIN_CHAR_SELECT_{lid}_ANY"/>\n'
        "\t</TypeQuotes>\n</Database>\n",
    )
    write(
        out / "data/leaders-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{lid}_ABILITY_MOD",
                "COLLECTION_PLAYER_CITIES",
                s["yield"],
                s["amount"],
                f"LOC_{trait}_NAME",
            )
        ),
    )
    write(
        out / "data/playercolors.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n\t<PlayerColors>\n\t\t<Row>\n'
        f"\t\t\t<Type>{lid}</Type>\n\t\t\t<Usage>Unique</Usage>\n"
        f"\t\t\t<PrimaryColor>{s.get('primary', 'COLOR_STANDARD_BLUE_DK')}</PrimaryColor>\n"
        f"\t\t\t<SecondaryColor>{s.get('secondary', 'COLOR_STANDARD_YELLOW_LT')}</SecondaryColor>\n"
        "\t\t</Row>\n\t</PlayerColors>\n</Database>\n",
    )
    aq, ex, mo = s["path"]

    def unlock(age, civ):
        return (
            f'\t\t<Row LeaderDomain="StandardLeaders" LeaderType="{lid}" AgeDomain="StandardAges" '
            f'AgeType="{age}" Type="{civ}" Kind="KIND_CIVILIZATION" Name="LOC_{civ}_NAME" '
            f'Description="LOC_{civ}_DESCRIPTION" Icon="{civ}"/>'
        )

    def bias(domain, civ):
        return (
            f'\t\t<Row CivilizationDomain="{domain}" CivilizationType="{civ}" '
            f'LeaderDomain="StandardLeaders" LeaderType="{lid}" Bias="4" '
            f'ReasonType="LOC_UNLOCK_PLAY_AS_{lid}_{civ}_TOOLTIP" '
            f'ChoiceType="LOC_CREATE_GAME_HISTORICAL_CHOICE"/>'
        )

    write(
        out / "config/config.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Leaders>\n\t\t<Row LeaderType="{lid}" LeaderName="LOC_{lid}_NAME" '
        f'LeaderDescription="LOC_{lid}_DESCRIPTION" LeaderIcon="{lid}"/>\n\t</Leaders>\n'
        f'\t<LeaderItems>\n\t\t<Row LeaderType="{lid}" Type="{trait}" Kind="KIND_TRAIT" '
        f'Name="LOC_{trait}_NAME" Description="LOC_{trait}_DESCRIPTION"/>\n\t</LeaderItems>\n'
        f'\t<LeaderTags>\n\t\t<Row LeaderType="{lid}" TagType="{tag_trait}"/>\n'
        f'\t\t<Row LeaderType="{lid}" TagType="TAG_GENDER_{s.get("gender", "UNKNOWN")}"/>\n\t</LeaderTags>\n'
        f'\t<LeaderQuotes>\n\t\t<Row LeaderType="{lid}" Quote="LOC_MAIN_CHAR_SELECT_{lid}_ANY"/>\n'
        "\t</LeaderQuotes>\n"
        "\t<LeaderUnlocks>\n"
        f"{unlock('AGE_ANTIQUITY', aq)}\n{unlock('AGE_EXPLORATION', ex)}\n{unlock('AGE_MODERN', mo)}\n"
        "\t</LeaderUnlocks>\n"
        "\t<LeaderCivilizationBias>\n"
        f"{bias('AntiquityAgeCivilizations', aq)}\n{bias('ExplorationAgeCivilizations', ex)}\n"
        f"{bias('ModernAgeCivilizations', mo)}\n"
        "\t</LeaderCivilizationBias>\n</Database>\n",
    )
    for fname, mgr, path in [
        ("ui/game.js", "LeaderModelManager", "/base-standard/ui/diplomacy/leader-model-manager.js"),
        (
            "ui/shell.js",
            "LeaderSelectModelManager",
            "/core/ui/shell/leader-select/leader-select-model-manager.js",
        ),
    ]:
        write(
            out / fname,
            f"// Optional model remap (needs Izica's Leader Model Changer). Fallback model is playable.\n"
            f"import {mgr} from '{path}';\n\n"
            f"{mgr}.modelMap = {{\n\t...{mgr}.modelMap,\n\t{lid}: 'LEADER_DEFAULT_GAME_ASSET',\n}};\n",
        )
    rows = [
        (name_t, f"Leader: {s['name']}"),
        (desc_t, s["desc"]),
        (f"LOC_{lid}_NAME", s["name"]),
        (f"LOC_{lid}_DESCRIPTION", s["flavor"]),
        (f"LOC_{trait}_NAME", s["ability"]),
        (f"LOC_{trait}_DESCRIPTION", s["effect_text"]),
        (f"LOC_MAIN_CHAR_SELECT_{lid}_ANY", s["quote"]),
    ]
    for civ in (aq, ex, mo):
        rows.append(
            (
                f"LOC_UNLOCK_PLAY_AS_{lid}_{civ}_TOOLTIP",
                f"[B]{s['name']}[/B] leads this civilization well.",
            )
        )
    write(out / "text/en_us/en_US_Text.xml", text_db(rows))


def build_civilization(s: dict) -> None:
    slug = slugify(s["name"])
    cid = "CIVILIZATION_" + upper_id(s["name"])
    trait = f"TRAIT_{cid}"
    mod_id = f"lou-civilization-{slug}"
    out = OUT_ROOT / "civilization" / slug
    name_t, desc_t = f"LOC_MODULE_{cid}_NAME", f"LOC_MODULE_{cid}_DESCRIPTION"
    age = s.get("age", "AGE_ANTIQUITY")
    crit = {
        "AGE_ANTIQUITY": "antiquity-age",
        "AGE_EXPLORATION": "exploration-age",
        "AGE_MODERN": "modern-age",
    }[age]
    age_tag = {
        "AGE_ANTIQUITY": "TAG_CIV_ANTIQUITY",
        "AGE_EXPLORATION": "TAG_CIV_EXPLORATION",
        "AGE_MODERN": "TAG_CIV_MODERN",
    }[age]
    domain = {
        "AGE_ANTIQUITY": "AntiquityAgeCivilizations",
        "AGE_EXPLORATION": "ExplorationAgeCivilizations",
        "AGE_MODERN": "ModernAgeCivilizations",
    }[age]

    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": crit,
                    "actions": [
                        (
                            "UpdateDatabase",
                            ["data/civilization.xml", "data/civilization-gameeffects.xml"],
                        ),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
                {
                    "id": f"{mod_id}-shell",
                    "scope": "shell",
                    "criteria": "always",
                    "actions": [
                        ("UpdateDatabase", ["config/config.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/civilization.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{cid}" Kind="KIND_CIVILIZATION"/>\n'
        f'\t\t<Row Type="{trait}" Kind="KIND_TRAIT"/>\n\t</Types>\n'
        f'\t<Civilizations>\n\t\t<Row CivilizationType="{cid}" Name="LOC_{cid}_NAME" '
        f'Description="LOC_{cid}_DESCRIPTION" Adjective="LOC_{cid}_ADJECTIVE" '
        f'StartingCivilizationLevelType="CIVILIZATION_LEVEL_FULL_CIV" RandomCityNameDepth="10"/>\n'
        "\t</Civilizations>\n"
        f'\t<Traits>\n\t\t<Row TraitType="{trait}" InternalOnly="true" Name="LOC_{trait}_NAME" '
        f'Description="LOC_{trait}_DESCRIPTION"/>\n\t</Traits>\n'
        f'\t<CivilizationTraits>\n\t\t<Row CivilizationType="{cid}" TraitType="{trait}"/>\n'
        "\t</CivilizationTraits>\n"
        f'\t<TraitModifiers>\n\t\t<Row TraitType="{trait}" ModifierId="{cid}_ABILITY_MOD"/>\n'
        "\t</TraitModifiers>\n"
        f'\t<Civilization_Tags>\n\t\t<Row CivilizationType="{cid}" TagType="{age_tag}"/>\n'
        f'\t\t<Row CivilizationType="{cid}" TagType="{s.get("ctag", "TAG_CIV_CULTURAL")}"/>\n'
        "\t</Civilization_Tags>\n"
        f'\t<StartBiasTerrains>\n\t\t<Row CivilizationType="{cid}" '
        f'TerrainType="{s.get("terrain", "TERRAIN_GRASS")}" Score="20"/>\n\t</StartBiasTerrains>\n'
        "</Database>\n",
    )
    write(
        out / "data/civilization-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{cid}_ABILITY_MOD",
                "COLLECTION_PLAYER_CITIES",
                s["yield"],
                s["amount"],
                f"LOC_{trait}_NAME",
            )
        ),
    )
    write(
        out / "config/config.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Civilizations>\n\t\t<Row CivilizationType="{cid}" CivilizationName="LOC_{cid}_NAME" '
        f'CivilizationFullName="LOC_{cid}_NAME" CivilizationDescription="LOC_{cid}_DESCRIPTION" '
        f'CivilizationIcon="{cid}" Domain="{domain}"/>\n\t</Civilizations>\n'
        f'\t<CivilizationTags>\n\t\t<Row CivilizationType="{cid}" '
        f'TagType="{s.get("ctag", "TAG_CIV_CULTURAL")}"/>\n\t</CivilizationTags>\n'
        f'\t<CivilizationItems>\n\t\t<Row CivilizationDomain="{domain}" CivilizationType="{cid}" '
        f'Type="{trait}" Kind="KIND_TRAIT" Name="LOC_{trait}_NAME" '
        f'Description="LOC_{trait}_DESCRIPTION"/>\n\t</CivilizationItems>\n</Database>\n',
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Civilization: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{cid}_NAME", s["name"]),
                (f"LOC_{cid}_DESCRIPTION", s["flavor"]),
                (f"LOC_{cid}_ADJECTIVE", s["adjective"]),
                (f"LOC_{trait}_NAME", s["ability"]),
                (f"LOC_{trait}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_tradition(s: dict) -> None:
    slug = slugify(s["name"])
    tid = "TRADITION_" + upper_id(s["name"])
    mod_id = f"lou-policy-{slug}"
    out = OUT_ROOT / "policy-tradition" / slug
    name_t, desc_t = f"LOC_MODULE_{tid}_NAME", f"LOC_MODULE_{tid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "antiquity-age",
                    "actions": [
                        (
                            "UpdateDatabase",
                            ["data/tradition.xml", "data/tradition-gameeffects.xml"],
                        ),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/tradition.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{tid}" Kind="KIND_TRADITION"/>\n\t</Types>\n'
        f'\t<Traditions>\n\t\t<Row TraditionType="{tid}" Name="LOC_{tid}_NAME" '
        f'Description="LOC_{tid}_DESCRIPTION"/>\n\t</Traditions>\n'
        f'\t<TraditionModifiers>\n\t\t<Row TraditionType="{tid}" ModifierId="{tid}_MOD"/>\n'
        "\t</TraditionModifiers>\n</Database>\n",
    )
    write(
        out / "data/tradition-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{tid}_MOD", "COLLECTION_PLAYER_CITIES", s["yield"], s["amount"], f"LOC_{tid}_NAME"
            )
        ),
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Policy: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{tid}_NAME", s["name"]),
                (f"LOC_{tid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_tree_node(s: dict, kind: str) -> None:
    """kind in {'tech','civic'}."""
    slug = slugify(s["name"])
    prefix = "NODE_TECH_" if kind == "tech" else "NODE_CIVIC_"
    nid = prefix + upper_id(s["name"])
    tree = "TREE_TECH_ANTIQUITY" if kind == "tech" else "TREE_CULTURE_ANTIQUITY"
    mod_id = f"lou-{kind}-{slug}"
    out = OUT_ROOT / kind / slug
    name_t, desc_t = f"LOC_MODULE_{nid}_NAME", f"LOC_MODULE_{nid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "antiquity-age",
                    "actions": [
                        ("UpdateDatabase", [f"data/{kind}.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    unlock = ""
    if s.get("unlock"):
        ut, uk = s["unlock"]
        unlock = (
            f'\t<ProgressionTreeNodeUnlocks>\n\t\t<Row ProgressionTreeNodeType="{nid}" '
            f'TargetType="{ut}" TargetKind="{uk}"/>\n\t</ProgressionTreeNodeUnlocks>\n'
        )
    prereq = ""
    if s.get("prereq"):
        prereq = (
            f'\t<ProgressionTreePrereqs>\n\t\t<Row Node="{nid}" '
            f'PrereqNode="{s["prereq"]}"/>\n\t</ProgressionTreePrereqs>\n'
        )
    write(
        out / f"data/{kind}.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{nid}" Kind="KIND_TREE_NODE"/>\n\t</Types>\n'
        f'\t<ProgressionTreeNodes>\n\t\t<Row ProgressionTreeNodeType="{nid}" '
        f'ProgressionTree="{tree}" Name="LOC_{nid}_NAME" Cost="{s.get("cost", 80)}"/>\n'
        "\t</ProgressionTreeNodes>\n"
        f"{unlock}{prereq}</Database>\n",
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"{'Tech' if kind == 'tech' else 'Civic'}: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{nid}_NAME", s["name"]),
            ]
        ),
    )


def build_crisis(s: dict) -> None:
    slug = slugify(s["name"])
    cid = "CRISIS_" + upper_id(s["name"])
    mod_id = f"lou-crisis-{slug}"
    out = OUT_ROOT / "crisis" / slug
    name_t, desc_t = f"LOC_MODULE_{cid}_NAME", f"LOC_MODULE_{cid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "modern-age",
                    "actions": [
                        ("UpdateDatabase", ["data/crisis.xml", "data/crisis-gameeffects.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/crisis.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n'
        "<!-- UNCERTAIN: crisis schema is a structural guess. Confirm against shipped age-modern\n"
        "     data before use (see templates/crisis/README.md). -->\n<Database>\n"
        f'\t<Types>\n\t\t<Row Type="{cid}" Kind="KIND_CRISIS"/>\n\t</Types>\n'
        f'\t<Crises>\n\t\t<Row CrisisType="{cid}" Name="LOC_{cid}_NAME" '
        f'Description="LOC_{cid}_DESCRIPTION" Age="AGE_MODERN"/>\n\t</Crises>\n'
        f'\t<CrisisModifiers>\n\t\t<Row CrisisType="{cid}" ModifierId="{cid}_MOD"/>\n'
        "\t</CrisisModifiers>\n</Database>\n",
    )
    write(
        out / "data/crisis-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{cid}_MOD", "COLLECTION_PLAYER_CITIES", s["yield"], s["amount"], f"LOC_{cid}_NAME"
            )
        ),
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Crisis: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{cid}_NAME", s["name"]),
                (f"LOC_{cid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_ui(s: dict) -> None:
    slug = slugify(s["name"])
    uid = upper_id(s["name"])
    mod_id = f"lou-ui-{slug}"
    out = OUT_ROOT / "ui-mod" / slug
    name_t, desc_t = f"LOC_MODULE_UI_{uid}_NAME", f"LOC_MODULE_UI_{uid}_DESCRIPTION"
    js = f"ui/lou-ui-{slug}.js"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "always",
                    "actions": [("UIScripts", [js]), ("UpdateText", ["text/en_us/en_US_Text.xml"])],
                },
            ],
        ),
    )
    write(
        out / js,
        f"// {s['name']} — {s['desc']}\n"
        f"// PATTERN: UIScripts injection is verified; specific event names / module paths are\n"
        f"// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.\n\n"
        f"console.log('[lou-ui-{slug}] loaded');\n\n"
        "try {\n"
        "\tif (typeof engine !== 'undefined' && engine.on) {\n"
        f"\t\tengine.on('{s.get('event', 'PlayerTurnActivated')}', () => {{\n"
        f"\t\t\tconsole.log('[lou-ui-{slug}] {s['hook']}');\n"
        "\t\t});\n"
        "\t}\n"
        "} catch (e) {\n"
        f"\tconsole.warn('[lou-ui-{slug}] hook failed:', e);\n"
        "}\n",
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"UI: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_LOU_UI_{uid}_LABEL", s["name"]),
            ]
        ),
    )


def build_improvement(s: dict) -> None:
    slug = slugify(s["name"])
    uid = "IMPROVEMENT_" + upper_id(s["name"])
    mod_id = f"lou-improvement-{slug}"
    out = OUT_ROOT / "improvement" / slug
    name_t, desc_t = f"LOC_MODULE_{uid}_NAME", f"LOC_MODULE_{uid}_DESCRIPTION"
    bonus_y, bonus_a = s.get("bonus", ("YIELD_CULTURE", 1))
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "antiquity-age",
                    "actions": [
                        (
                            "UpdateDatabase",
                            ["data/improvement.xml", "data/improvement-gameeffects.xml"],
                        ),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/improvement.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{uid}" Kind="KIND_CONSTRUCTIBLE"/>\n\t</Types>\n'
        f'\t<Constructibles>\n\t\t<Row ConstructibleType="{uid}" Name="LOC_{uid}_NAME" '
        f'Description="LOC_{uid}_DESCRIPTION" ConstructibleClass="IMPROVEMENT" Cost="0" '
        f'Age="AGE_ANTIQUITY" PopulationCost="0"/>\n\t</Constructibles>\n'
        f'\t<Improvements>\n\t\t<Row ConstructibleType="{uid}" Buildable="true"/>\n\t</Improvements>\n'
        f'\t<Constructible_YieldChanges>\n\t\t<Row ConstructibleType="{uid}" '
        f'YieldType="{s["yield"]}" YieldChange="{s["amount"]}"/>\n\t</Constructible_YieldChanges>\n'
        f'\t<Constructible_ValidTerrains>\n\t\t<Row ConstructibleType="{uid}" '
        f'TerrainType="{s.get("terrain", "TERRAIN_FLAT")}"/>\n\t</Constructible_ValidTerrains>\n'
        f'\t<Constructible_ValidBiomes>\n\t\t<Row ConstructibleType="{uid}" '
        f'BiomeType="{s.get("biome", "BIOME_GRASSLAND")}"/>\n\t</Constructible_ValidBiomes>\n'
        f'\t<ConstructibleModifiers>\n\t\t<Row ConstructibleType="{uid}" '
        f'ModifierId="{uid}_MOD"/>\n\t</ConstructibleModifiers>\n</Database>\n',
    )
    write(
        out / "data/improvement-gameeffects.xml",
        gameeffects(
            yield_modifier(f"{uid}_MOD", "COLLECTION_OWNER", bonus_y, bonus_a, f"LOC_{uid}_NAME")
        ),
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Improvement: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{uid}_NAME", s["name"]),
                (f"LOC_{uid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_resource(s: dict) -> None:
    slug = slugify(s["name"])
    uid = "RESOURCE_" + upper_id(s["name"])
    mod_id = f"lou-resource-{slug}"
    out = OUT_ROOT / "resource" / slug
    name_t, desc_t = f"LOC_MODULE_{uid}_NAME", f"LOC_MODULE_{uid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "always",
                    "actions": [
                        ("UpdateDatabase", ["data/resource.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/resource.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{uid}" Kind="KIND_RESOURCE"/>\n\t</Types>\n'
        f'\t<Resources>\n\t\t<Row ResourceType="{uid}" Name="LOC_{uid}_NAME" '
        f'Description="LOC_{uid}_DESCRIPTION" ResourceClassType="{s.get("rclass", "RESOURCECLASS_LUXURY")}" '
        f'Tradeable="true"/>\n\t</Resources>\n'
        f'\t<Resource_YieldChanges>\n\t\t<Row ResourceType="{uid}" '
        f'YieldType="{s["yield"]}" YieldChange="{s["amount"]}"/>\n\t</Resource_YieldChanges>\n'
        f'\t<Resource_ValidTerrains>\n\t\t<Row ResourceType="{uid}" '
        f'TerrainType="{s.get("terrain", "TERRAIN_FLAT")}"/>\n\t</Resource_ValidTerrains>\n'
        f'\t<Resource_ValidBiomes>\n\t\t<Row ResourceType="{uid}" '
        f'BiomeType="{s.get("biome", "BIOME_GRASSLAND")}"/>\n\t</Resource_ValidBiomes>\n</Database>\n',
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Resource: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{uid}_NAME", s["name"]),
                (f"LOC_{uid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_religion(s: dict) -> None:
    slug = slugify(s["name"])
    rid = "RELIGION_" + upper_id(s["name"])
    bid = "BELIEF_" + upper_id(s["name"])
    mod_id = f"lou-religion-{slug}"
    out = OUT_ROOT / "religion" / slug
    name_t, desc_t = f"LOC_MODULE_{rid}_NAME", f"LOC_MODULE_{rid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "exploration-age",
                    "actions": [
                        ("UpdateDatabase", ["data/religion.xml", "data/religion-gameeffects.xml"]),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/religion.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{rid}" Kind="KIND_RELIGION"/>\n'
        f'\t\t<Row Type="{bid}" Kind="KIND_BELIEF"/>\n\t</Types>\n'
        f'\t<Religions>\n\t\t<Row ReligionType="{rid}" Name="LOC_{rid}_NAME" '
        f'Description="LOC_{rid}_DESCRIPTION" Icon="{rid}"/>\n\t</Religions>\n'
        f'\t<Beliefs>\n\t\t<Row BeliefType="{bid}" Name="LOC_{bid}_NAME" '
        f'Description="LOC_{bid}_DESCRIPTION" BeliefClassType="{s.get("belief_class", "BELIEF_CLASS_FOLLOWER")}"/>\n'
        "\t</Beliefs>\n"
        f'\t<BeliefModifiers>\n\t\t<Row BeliefType="{bid}" ModifierId="{bid}_MOD"/>\n'
        "\t</BeliefModifiers>\n</Database>\n",
    )
    write(
        out / "data/religion-gameeffects.xml",
        gameeffects(
            yield_modifier(
                f"{bid}_MOD", "COLLECTION_PLAYER_CITIES", s["yield"], s["amount"], f"LOC_{bid}_NAME"
            )
        ),
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Religion: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{rid}_NAME", s["name"]),
                (f"LOC_{rid}_DESCRIPTION", s["flavor"]),
                (f"LOC_{bid}_NAME", s["belief"]),
                (f"LOC_{bid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


def build_promotion(s: dict) -> None:
    slug = slugify(s["name"])
    pid = "PROMOTION_" + upper_id(s["name"])
    mod_id = f"lou-promotion-{slug}"
    out = OUT_ROOT / "promotion" / slug
    name_t, desc_t = f"LOC_MODULE_{pid}_NAME", f"LOC_MODULE_{pid}_DESCRIPTION"
    write(
        out / f"{mod_id}.modinfo",
        modinfo(
            mod_id,
            name_t,
            desc_t,
            [
                {
                    "id": f"{mod_id}-game",
                    "scope": "game",
                    "criteria": "always",
                    "actions": [
                        (
                            "UpdateDatabase",
                            ["data/promotion.xml", "data/promotion-gameeffects.xml"],
                        ),
                        ("UpdateText", ["text/en_us/en_US_Text.xml"]),
                    ],
                },
            ],
        ),
    )
    write(
        out / "data/promotion.xml",
        '<?xml version="1.0" encoding="utf-8"?>\n<Database>\n'
        f'\t<Types>\n\t\t<Row Type="{pid}" Kind="KIND_UNIT_PROMOTION"/>\n\t</Types>\n'
        f'\t<UnitPromotions>\n\t\t<Row UnitPromotionType="{pid}" Name="LOC_{pid}_NAME" '
        f'Description="LOC_{pid}_DESCRIPTION" PromotionClass="{s.get("pclass", "PROMOTION_CLASS_INFANTRY")}" '
        f'Tier="1" Level="1"/>\n\t</UnitPromotions>\n'
        f'\t<UnitPromotionModifiers>\n\t\t<Row UnitPromotionType="{pid}" ModifierId="{pid}_MOD"/>\n'
        "\t</UnitPromotionModifiers>\n</Database>\n",
    )
    write(
        out / "data/promotion-gameeffects.xml",
        gameeffects(
            f'\t<Modifier id="{pid}_MOD" collection="COLLECTION_UNIT" '
            f'effect="EFFECT_ADJUST_UNIT_BASE_COMBAT_STRENGTH">\n'
            f'\t\t<Argument name="Amount">{s.get("amount", 5)}</Argument>\n'
            f'\t\t<Argument name="Tooltip">LOC_{pid}_NAME</Argument>\n'
            "\t</Modifier>"
        ),
    )
    write(
        out / "text/en_us/en_US_Text.xml",
        text_db(
            [
                (name_t, f"Promotion: {s['name']}"),
                (desc_t, s["desc"]),
                (f"LOC_{pid}_NAME", s["name"]),
                (f"LOC_{pid}_DESCRIPTION", s["effect_text"]),
            ]
        ),
    )


# --------------------------------------------------------------------------------------------------
# specs
# --------------------------------------------------------------------------------------------------
def load_specs() -> dict:
    """Import the curated specs, ensuring the script directory is importable."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from mod_specs import SPECS

    return SPECS


BUILDERS = {
    "memento": build_memento,
    "wonder": lambda s: build_constructible(s, "wonder"),
    "new-building": lambda s: build_constructible(s, "new-building"),
    "unique-building": lambda s: build_constructible(s, "unique-building"),
    "new-unit": lambda s: build_unit(s, unique=False),
    "unique-unit": lambda s: build_unit(s, unique=True),
    "leader": build_leader,
    "civilization": build_civilization,
    "policy-tradition": build_tradition,
    "tech": lambda s: build_tree_node(s, "tech"),
    "civic": lambda s: build_tree_node(s, "civic"),
    "crisis": build_crisis,
    "ui-mod": build_ui,
    "improvement": build_improvement,
    "resource": build_resource,
    "religion": build_religion,
    "promotion": build_promotion,
}


def main(argv: list[str]) -> int:
    specs = load_specs()
    types = argv if argv else list(BUILDERS)
    total = 0
    for t in types:
        if t not in BUILDERS:
            print(f"unknown type: {t}")
            return 2
        for s in specs[t]:
            BUILDERS[t](s)
        print(f"{t}: generated {len(specs[t])} mods")
        total += len(specs[t])
    print(f"\nTotal: {total} mods into {OUT_ROOT.relative_to(REPO_ROOT)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
