# Tech template

**Verification: PATTERN / UNCERTAIN** — Civ VII technologies are nodes on a per-age progression
tree. The table shapes here follow the community modding-tools schema, but node `Kind`, the prereq
table, and tree-grid placement are **not confirmed** in this project's research. Mirror a shipped
tech node from `Base/modules/age-antiquity/data/` before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-tech-template.modinfo` | Manifest, age-gated. |
| `data/tech.xml` | `ProgressionTreeNodes` + `ProgressionTreeNodeUnlocks` + prereqs. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-tech-template`, and the `LOC_*` text.
2. Set `ProgressionTree` to the right age tree (`TREE_TECH_{ANTIQUITY|EXPLORATION|MODERN}` — confirm
   exact ids).
3. Point `ProgressionTreeNodeUnlocks` at what the tech unlocks (a unit, building, etc.).
4. Set `ProgressionTreePrereqs.PrereqNode` to an existing node so it slots into the tree.

## Notes — confirm against shipped data

- **UNCERTAIN:** `KIND_TREE_NODE` name; the exact tree ids; `ProgressionTreePrereqs` column names;
  and whether visual placement needs extra `ProgressionTreeNodeColumns`/UI rows. These are the most
  likely to need fixing.
- Civics use the same machinery on the **culture** trees — see the `civic` template.
