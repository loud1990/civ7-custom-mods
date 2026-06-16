# Examples — fan favorites missing from Civ VII

Worked example mods that recreate beloved content from earlier Civilization games (Civ IV / V / VI)
that **isn't in the Civ VII base game**. Each is a complete, installable mod built from the matching
[`../templates/`](../templates/) template, with real flavor and tuned numbers — use them as
reference implementations or play them directly.

| Example | Type | From past Civ games | Why it's here |
|---|---|---|---|
| [`hanging-gardens`](hanging-gardens/) | Wonder | Hanging Gardens (Civ I–VI) | Not in Civ VII's base wonder list. Growth/Food. |
| [`great-library`](great-library/) | Wonder | Great Library (Civ IV–VI) | Iconic science wonder, absent from base. |
| [`colossus`](colossus/) | Wonder | Colossus (Civ IV–VI) | Classic coastal trade wonder, absent from base. |
| [`catapult`](catapult/) | Unit | Catapult (Civ I–VI) | Dedicated ranged siege engine; Civ VII leans on rams/towers. |
| [`babylon`](babylon/) | Civilization | Babylon (Civ IV–VI) | The definitive science civ, not in Civ VII's roster. |
| [`bowman`](bowman/) | Unique unit | Bowman (Civ V, Babylon UU) | Babylon's signature early ranged unit. Pairs with `babylon`. |
| [`montezuma`](montezuma/) | Leader | Montezuma (Civ I–VI) | Legendary warmonger, missing from Civ VII's base leaders. |
| [`memento-wonder-of-the-ancient-world`](memento-wonder-of-the-ancient-world/) | Memento | Great Engineer (Civ IV–VI) | Nostalgic nod to the wonder-rushing Great Engineer, via Civ VII's memento system. |
| [`liberty-policy`](liberty-policy/) | Policy / Tradition | Liberty (Civ V social policy) | Reborn as a Civ VII tradition focused on growth. |

## Verification

These inherit the verification tier of their template (see [`../CLAUDE.md`](../CLAUDE.md)):

- **VERIFIED** patterns: `montezuma` (leader), `memento-wonder-of-the-ancient-world` (memento).
- **PATTERN** (confirm tables against shipped data before distributing): the wonders, `catapult`,
  `babylon`, `bowman`, `liberty-policy`.

Where a classic effect has no confirmed Civ VII implementation (e.g. "free tech," "extra trade
route," "Culture from kills"), the example substitutes the nearest **verified** flat-yield effect
and notes it in the file comments — the same substitution policy used in the leader-mods project.

All 9 examples pass `python scripts/validate_templates.py examples/*` (XML well-formed, modinfo
references resolve).

## Notable combos

- **Babylon + Bowman:** install both `babylon/` and `bowman/` to get the civ and its unique unit
  together. `babylon` lists `UNIT_BOWMAN` in its `CivilizationItems`; `bowman` defines the unit and
  binds it to `CIVILIZATION_BABYLON`.
- **Montezuma + Babylon:** Montezuma uses base civs (Maya/Inca/Mexico); to let him lead Babylon, add
  a `CIVILIZATION_BABYLON` row to his `LeaderUnlocks`/`LeaderCivilizationBias`.

## Install

Copy any folder into your Civ VII `Mods/` directory (paths in the top-level
[`../README.md`](../README.md)), enable it under **Additional Content → Mods**, and check
`Logs/Database.log` on first load.
