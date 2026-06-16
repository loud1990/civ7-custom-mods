# Resource template

**Verification: PATTERN** — a new map resource (bonus / luxury / strategic). Column and
valid-placement table names follow the community modding-tools schema; confirm against a shipped
resource (`Base/modules/.../data/resources.xml`) before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-resource-template.modinfo` | Manifest (always — resources persist across ages). |
| `data/resource.xml` | `Resources` row + `Resource_YieldChanges` + valid terrain/biome. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-resource-template`, and the `LOC_*` text.
2. Set `ResourceClassType` (`RESOURCECLASS_BONUS` / `_LUXURY` / `_STRATEGIC`) and yields.
3. Control spawning with the `Resource_Valid*` tables.

## Notes — confirm against shipped data

- **UNCERTAIN:** exact `ResourceClassType` id strings; the valid-placement table names; and whether a
  resource needs a tech to be revealed/harvested. Diff a shipped resource.
- A custom icon needs the icon pipeline (ImportFiles + IconDefinitions, id `RESOURCE_LOU_TEMPLATE`).
- Resources often pair with an improvement that harvests them (see the `improvement` template).
