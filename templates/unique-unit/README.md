# Unique unit template

**Verification: PATTERN** — a unique unit is a normal unit plus a replacement link binding it to one
civilization. The exact replacement table (`UnitReplaces` / `Unit_ReplacedUnitProductionItems`) and
its columns are **UNCERTAIN**; confirm against a shipped unique unit (e.g. the Roman Legion) before
shipping.

## Files

| File | Purpose |
|---|---|
| `lou-unique-unit-template.modinfo` | Manifest, age-gated. |
| `data/unique-unit.xml` | Unit definition + `UnitReplaces` + civ binding. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_UNIQUE`, `lou-unique-unit-template`, and the `LOC_*` text.
2. Set `UnitReplaces.ReplacesUnitType` to the base unit it supersedes (e.g. `UNIT_WARRIOR`).
3. Set the owning civ in `CivilizationItems` (default `CIVILIZATION_ROME`).
4. Make it stronger/cheaper/faster than the base unit, and consider a unique ability via a
   GameEffects modifier bound through the unit's tags or the civ's trait.

## Notes

- Same 3D-art limitation as `new-unit`: inherits a base model unless remapped.
- **UNCERTAIN:** the civ-binding table — match whichever shape your shipped reference uses.
- Pairs with the `civilization` template.
