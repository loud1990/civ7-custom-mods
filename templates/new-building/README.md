# New building template

**Verification: PATTERN** — constructible table/column names follow the community modding-tools
schema. Before shipping, diff against a shipped building (e.g. `BUILDING_LIBRARY`) in
`Base/modules/age-antiquity/data/` to confirm optional columns and district validity.

A new buildable Building with flat yields plus an optional conditional bonus.

## Files

| File | Purpose |
|---|---|
| `lou-new-building-template.modinfo` | Manifest, **age-gated** (Antiquity by default). |
| `data/buildings.xml` | `Types` + `Constructibles` + `Buildings` + yields + valid districts. |
| `data/buildings-gameeffects.xml` | Optional conditional bonus modifier (delete if unused). |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-new-building-template`, and the `LOC_*` text.
2. Set the age in **both** the `Criteria` (`AgeInUse`) and the `Constructibles.Age` column — they
   must match.
3. Tune `Cost`, yields (`Constructible_YieldChanges`), and valid districts.
4. For a custom icon, add `icons/*.png` + `ImportFiles` + a `data/icons/icons.xml` `IconDefinitions`
   row with `ID="BUILDING_LOU_TEMPLATE"` (see schema reference §11).

## Notes

- `ConstructibleClass` must be `BUILDING` here. See the `wonder` and `unique-building` templates for
  the other shapes.
- **UNCERTAIN:** whether `DISTRICT_URBAN` is the exact district id in your target age, and the full
  set of optional `Buildings` columns. Confirm against shipped data.
