# Civic template

**Verification: PATTERN / UNCERTAIN** — civics use the same progression-tree machinery as techs, on
the **culture** trees, and usually unlock a Tradition. Same confirmation caveats as the `tech`
template — mirror a shipped civic node before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-civic-template.modinfo` | Manifest, age-gated. |
| `data/civic.xml` | Culture-tree node + unlocks (a Tradition) + prereqs. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-civic-template`, and the `LOC_*` text.
2. Set `ProgressionTree` to `TREE_CULTURE_{ANTIQUITY|EXPLORATION|MODERN}` (confirm exact ids).
3. Pair with the `policy-tradition` template: define `TRADITION_LOU_TEMPLATE` there and this civic
   unlocks it via `ProgressionTreeNodeUnlocks`.
4. Set a sensible `PrereqNode`.

## Notes

- Same **UNCERTAIN** items as the tech template (node Kind, tree ids, prereq columns, grid layout).
