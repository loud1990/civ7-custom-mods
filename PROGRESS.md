# Progress

## Goal

Build a library of reusable, copy-ready Civ VII mod **base templates** covering every common
content type — extending the verified leader-mod research to mementos, wonders, buildings, units,
leaders, civilizations, policies (traditions), techs, civics, crises, unique units, unique
buildings, and UI mods.

## Log

### 2026-06-15

- Studied `~/Development/civ7-custom-leader-mods/` (research notes, Jinja2 templates, generated
  mods). Carried the verified schema knowledge into `docs/civ7-schema-reference.md`.
- Wrote `CLAUDE.md` (project rules + verification tiers) and `README.md` (template index + usage).
- Scaffolded `templates/<type>/` directories for all 13 content types.
- Authored all 13 templates as complete copy-ready mod folders, each with its own README and
  verification tier:
  - **VERIFIED:** `memento`, `leader`.
  - **PATTERN:** `new-building`, `wonder`, `unique-building`, `new-unit`, `unique-unit`,
    `policy-tradition`, `civilization`, `tech`, `civic`, `ui-mod`.
  - **UNCERTAIN:** `crisis` (Modern-age crisis schema not in verified research; scaffold only,
    must inspect shipped `age-modern` data before use).
- Wrote `scripts/validate_templates.py` (XML well-formedness + modinfo id/reference checks).
- Ran the validator: **13/13 mod folders OK, 0 errors**.

### 2026-06-15 (examples — fan favorites missing from Civ VII)

- Built 9 worked example mods in `examples/`, each recreating beloved content from earlier Civ
  games that is absent from Civ VII base, derived from the matching template:
  - **Wonders:** Hanging Gardens, Great Library, Colossus.
  - **Units:** Catapult (siege), Bowman (Babylon unique unit).
  - **Civilization:** Babylon (science civ; unlocks the Bowman).
  - **Leader:** Montezuma ("Sacrificial Captives" + aggressive agenda; Maya/Inca/Mexico path).
  - **Memento:** Great Engineer's Tools (nod to the wonder-rushing Great Engineer).
  - **Policy/Tradition:** Liberty (Civ V social policy reborn as a tradition).
- Applied the effects-substitution policy: classic effects without a confirmed Civ VII
  implementation (free tech, extra trade route, Culture-from-kills) use the nearest verified
  flat-yield effect, noted inline.
- Wrote `examples/README.md` (origins + verification + combos) and linked it from the top README.
- Ran the validator over `examples/*`: **9/9 OK, 0 errors**.

### 2026-06-15 (10 of each type — generated library)

- Wrote `scripts/generate_mods.py` (stdlib-only generator with a builder per type, output mirrors
  the validated templates) and `scripts/mod_specs.py` (curated specs: 10 classic-Civ entries per
  type, 130 total — wonders like Petra/Oracle/Terracotta Army, units like the Immortal/Hoplite/
  Conquistador, leaders like Gandhi/Saladin/Wu Zetian, civs like Sumeria/Aztec/Korea, Civ V policy
  trees, classic techs/civics, disaster crises, and QoL UI mods).
- Generated all 130 mods into `generated/<type>/` (exactly 10 each).
- Validated the full suite (`templates/* examples/* generated/*/*`): **152 mod folders OK,
  0 errors**.
- Wrote `generated/README.md` and linked the library from the top README.

## Status

Complete. **13 base templates** + **9 worked examples** + **130 generated mods (10/type)** =
**152 mod folders**, all passing `python scripts/validate_templates.py`. To make a mod: copy any
folder, find-and-replace the id/prefix/`LOC_*` tokens, then validate. PATTERN/UNCERTAIN content
should additionally be diffed against shipped game data before distribution (each README says which
tables to confirm). Regenerate/extend the library via `scripts/mod_specs.py` + `generate_mods.py`.
