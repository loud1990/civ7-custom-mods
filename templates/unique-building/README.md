# Unique building template

**Verification: PATTERN** — a unique building is a normal constructible plus (a) a
`Constructible_Replaces` link and (b) a civ binding. The exact civ-binding table is **UNCERTAIN**;
confirm against a shipped unique building/quarter before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-unique-building-template.modinfo` | Manifest, age-gated. |
| `data/unique-building.xml` | Constructible + `Constructible_Replaces` + civ binding + modifier. |
| `data/unique-building-gameeffects.xml` | The bonus that beats the replaced building. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_UNIQUE`, `lou-unique-building-template`, and the `LOC_*` text.
2. Set `Constructible_Replaces.ReplacesConstructibleType` to the base building you want to supersede
   (e.g. `BUILDING_LIBRARY`, `BUILDING_GRANARY`).
3. Set the owning civ in `CivilizationItems` (default `CIVILIZATION_ROME`).
4. Make the unique strictly better than what it replaces (higher yields + a modifier bonus).

## Notes

- **UNCERTAIN:** whether civ-binding uses `CivilizationItems`, `CivilizationItemSets`, or a
  `TraitType` unlock. Two shipped patterns exist — diff a real unique building and match it.
- Pairs naturally with the `civilization` template (define the civ there, the unique here, or merge
  both into one mod).
