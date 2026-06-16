# UI mod template

**Verification: PATTERN** — `UIScripts` injecting JS into the game UI is a verified mechanism (it's
how the leader model-changer addon works). The specific event names and base-module paths you hook
are version-dependent and **UNCERTAIN** — confirm them against the shipped `base-standard`/`core` UI
scripts and guard your hooks defensively.

## Files

| File | Purpose |
|---|---|
| `lou-ui-mod-template.modinfo` | Manifest. Injects the script via `<UIScripts>` (game scope). |
| `ui/lou-ui-mod.js` | Entry point: event-hook example + base-panel-patch example. |
| `text/en_us/en_US_Text.xml` | Strings your UI can show via `Locale.compose("LOC_...")`. |

## Customize

1. Replace `lou-ui-mod`, `lou-ui-mod-template`, and the `LOC_*` text.
2. Decide scope: `scope="game"` (in-match UI) or `scope="shell"` (main menu / setup). You can add a
   second ActionGroup for the other scope.
3. Implement your behavior in `ui/lou-ui-mod.js`. Prefer wrapping existing base-game module methods
   over rebuilding panels.

## Notes

- Find real module paths and event names under the game's `/base-standard/ui/` and `/core/ui/`
  directories (in the official mirror). They change between patches — keep hooks in `try/catch`.
- Use `console.log` and watch the UI/script log to debug. Database/XML errors still go to
  `Logs/Database.log`.
- This is a code mod, so it can't be schema-validated the way the XML templates can — test in-game.
