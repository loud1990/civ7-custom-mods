# Generated mods — 10 per type

130 complete, copy-ready mods (10 of each of the 13 content types), produced by
[`../scripts/generate_mods.py`](../scripts/generate_mods.py) from the curated specs in
[`../scripts/mod_specs.py`](../scripts/mod_specs.py). Every folder mirrors the validated
[`../templates/`](../templates/) structure and passes the validator.

These recreate fan-favorite content from earlier Civilization games (Civ IV / V / VI) that is
missing from Civ VII's base game. Where a classic effect has no confirmed Civ VII implementation,
the generator substitutes the nearest **verified** flat-yield effect (same policy as the leader-mods
project).

## Contents

| Type | Count | Examples |
|---|---|---|
| `memento/` | 10 | Great Scientist's Notes, Golden Age Hourglass, Spy's Cipher, Worker's Tools |
| `wonder/` | 10 | Petra, The Oracle, Great Lighthouse, Terracotta Army, Machu Picchu, Chichen Itza |
| `new-building/` | 10 | Aqueduct, Bank, University, Workshop, Hospital, Observatory |
| `unique-building/` | 10 | Roman Basilica, Greek Lyceum, Mayan Observatory, Khmer Baray |
| `new-unit/` | 10 | Trebuchet, Pikeman, Crossbowman, Musketman, Trireme, Frigate, Cannon |
| `unique-unit/` | 10 | Immortal, War Elephant, Hoplite, Chu-Ko-Nu, Conquistador, Samurai, Cossack |
| `leader/` | 10 | Gandhi, Saladin, Shaka, Cyrus, Hammurabi, Pericles, Bismarck, Wu Zetian |
| `civilization/` | 10 | Sumeria, Zulu, Aztec, Scythia, Netherlands, Korea, Phoenicia, Nubia |
| `policy-tradition/` | 10 | Tradition, Honor, Piety, Rationalism, Freedom, Order (Civ V trees) |
| `tech/` | 10 | Bronze Working, Mathematics, Currency, Construction, Engineering |
| `civic/` | 10 | Code of Laws, Philosophy, Feudalism, Guilds, Theology, Humanism |
| `crisis/` | 10 | The Plague, Barbarian Invasion, Famine, Volcanic Winter, Rebellion |
| `ui-mod/` | 10 | Extended Tooltips, Yield Banner, Tech Tree Search, Combat Preview Plus |

## Verification

Each mod inherits its template's verification tier (see [`../CLAUDE.md`](../CLAUDE.md)):
**VERIFIED** for `memento`/`leader`; **PATTERN** for constructibles, units, civilizations,
traditions, and progression nodes; **UNCERTAIN** for `crisis`. Unique units/buildings reference base
unit/building ids (e.g. `UNIT_SPEARMAN`, `BUILDING_LIBRARY`) and base civs as replacement targets —
confirm those ids against shipped game data before distributing.

## Regenerate / extend

```bash
python scripts/generate_mods.py                 # all types
python scripts/generate_mods.py leader wonder   # selected types
python scripts/validate_templates.py generated/*/*
```

Add or edit entries in `scripts/mod_specs.py` and re-run. To turn one of these into a standalone
release, copy its folder out and rename as described in the top-level [`../README.md`](../README.md).
