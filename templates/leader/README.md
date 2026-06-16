# Leader template

**Verification: VERIFIED** — mirrors the official Ada Lovelace DLC leader and the working
Cromwell/Gilgamesh community mod. This is the most battle-tested template in the library.

A complete custom leader: ability trait, optional AI agenda, player colors, civ-path biases, and
optional 3D-model remap hooks.

## Files

| File | Scope | Purpose |
|---|---|---|
| `lou-leader-template.modinfo` | both | Manifest. |
| `data/leaders.xml` | game | `Types`/`Leaders`/`LeaderTraits`/`Traits`/`TraitModifiers`/start bias/quote. |
| `data/leaders-gameeffects.xml` | game | Ability modifier + optional agenda. |
| `data/playercolors.xml` | game | Unique player colors. |
| `config/config.xml` | shell | Leader select rows + civ-path unlocks/biases. |
| `text/en_us/en_US_Text.xml` | both | English strings. |
| `ui/game.js`, `ui/shell.js` | game/shell | Optional model remap (needs Izica's Leader Model Changer). |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-leader-template`, and the `LOC_*` text.
2. Edit the ability in `data/leaders-gameeffects.xml` (any verified effect from the schema ref §3).
3. Set attribute trait(s) and optional victory trait in `data/leaders.xml`, and matching
   `LeaderTags` chips in `config/config.xml`.
4. Choose the Antiquity/Exploration/Modern civ path (base civs only) in `config/config.xml`.
5. To enable the agenda, add `<Row TraitType="TRAIT_LEADER_LOU_TEMPLATE_ABILITY"
   ModifierId="LOU_TEMPLATE_AGENDA_MOD"/>` to `<TraitModifiers>` in `data/leaders.xml`.

## Notes

- **Icons:** for a portrait, add `lp_hex_*` / `lp_circ_*` PNGs (256/128/64) + extensionless copies,
  an `ImportFiles` block, and a `data/icons/leader-icons.xml` with `ID="LEADER_LOU_TEMPLATE"`
  (see schema ref §11; the leader-mods project has a working pipeline).
- **3D model:** custom leaders fall back to a generic model unless remapped via the `ui/*.js`
  files + Izica's Leader Model Changer dependency.
- Shell and game scopes are separate DBs — text is declared in both ActionGroups.
