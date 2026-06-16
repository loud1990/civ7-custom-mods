# Improvement template

**Verification: PATTERN** — a tile improvement is the third constructible class
(`ConstructibleClass="IMPROVEMENT"`). Table/column names follow the community modding-tools schema;
confirm against a shipped improvement (e.g. `IMPROVEMENT_FARM`, `IMPROVEMENT_MINE`) before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-improvement-template.modinfo` | Manifest, age-gated (Antiquity). |
| `data/improvement.xml` | `Constructibles` (class IMPROVEMENT) + `Improvements` + yields + valid terrain/biome. |
| `data/improvement-gameeffects.xml` | Optional conditional bonus (delete if unused). |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-improvement-template`, and the `LOC_*` text.
2. Set the worked-tile yields in `Constructible_YieldChanges`.
3. Restrict placement with `Constructible_ValidTerrains` / `Constructible_ValidBiomes` /
   `Constructible_ValidFeatures` / `Constructible_ValidResources`.
4. For a **civilization-unique improvement** (Sphinx, Pā, Chinampa…), add a `Constructible_Replaces`
   row and a `CivilizationItems` binding (see the `unique-building` template).

## Notes — confirm against shipped data

- **UNCERTAIN:** the `Improvements` row columns; whether improvements need a tech/civic unlock to be
  buildable; and the exact terrain/biome ids. Diff a shipped improvement.
- Improvements use **terrain/biome/feature/resource** validity, not `Constructible_ValidDistricts`.
