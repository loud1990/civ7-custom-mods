# New unit template

**Verification: PATTERN** — Units/Unit_Stats/Unit_Costs/TypeTags follow the community modding-tools
schema. Confirm columns against a shipped unit such as `UNIT_WARRIOR` before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-new-unit-template.modinfo` | Manifest, age-gated (Antiquity). |
| `data/units.xml` | `Types` + `Units` + `Unit_Stats` + `Unit_Costs` + class tags. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-new-unit-template`, and the `LOC_*` text.
2. Tune stats: `Combat` (melee), or `RangedCombat`+`Range` (ranged), or `Bombard` (siege);
   `BaseMoves`, `BaseSightRange`, cost.
3. Pick the right `Domain` (`DOMAIN_LAND`/`DOMAIN_SEA`/`DOMAIN_AIR`), `FormationClass`, `CoreClass`,
   and `UNIT_CLASS_*` tag.

## Notes

- **3D art:** new units inherit/fall back to a base model — there's no supported pipeline for new
  unit scenes. Use `UpdateVisualRemaps` to point at an existing model, or accept the fallback.
- **UNCERTAIN:** how the unit becomes trainable. Many units are unlocked by a progression-tree node
  rather than available from turn 1. To gate it behind research, remove the "available from start"
  assumption and add a `ProgressionTreeNodeUnlocks` row in a tech node (see the `tech` template).
- See `unique-unit` for the civ-specific replacement variant.
