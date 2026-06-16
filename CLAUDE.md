# Claude Project Instructions

This project is a **library of reusable base templates** for Civilization VII mods. It builds on the
verified modding research done in `~/Development/civ7-custom-leader-mods/` and extends it beyond
leaders to every common mod category: mementos, wonders, buildings, units, leaders, civilizations,
policies (traditions), techs, civics, crises, unique units, unique buildings, and UI mods.

Goals:

1. Each folder under `templates/` is a **complete, copy-ready mod folder** a modder can duplicate,
   find-and-replace the placeholder tokens, and install.
2. Placeholders use the convention `LOU_TEMPLATE` / `lou-<type>-template` / `LOC_LOU_*` so they are
   easy to grep and replace.
3. Every template has its own `README.md` documenting what to change, which parts are verified
   against shipped game files, and which are **UNCERTAIN** (need in-game testing).

Rules (carried from the leader-mods project):

1. Do **not** invent Civ VII database schema details. Anything not confirmed against a shipped
   game file or a working community mod is flagged `UNCERTAIN` in the template's README.
2. The authoritative schema reference is `docs/civ7-schema-reference.md`.
3. Keep templates minimal but complete — a modder should be able to install one unchanged and see
   it load without errors, then customize.
4. Validate XML well-formedness and modinfo references with `scripts/validate_templates.py` before
   claiming a template works.
5. Update `PROGRESS.md` after each meaningful step.

Verification tiers used throughout:

- **VERIFIED** — confirmed against shipped game files (official mirror) or the working Cromwell/
  Gilgamesh community leader mod.
- **PATTERN** — follows a documented community pattern (izica modding tools constants, community
  docs) but not directly confirmed by a shipped example in this project's research.
- **UNCERTAIN** — plausible/structural guess; must be tested in-game and cross-checked against the
  actual `Base/modules/*` data files before shipping.
