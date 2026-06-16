// UI mod entry point. Injected by <UIScripts> in the .modinfo.
//
// VERIFIED pattern: UIScripts run JS in the game's UI context. The reliable, low-risk technique is
// to import a base-game UI module and patch/extend it (the same approach the leader model-changer
// addon uses). Anything that reaches into private UI internals is PATTERN/UNCERTAIN and can break
// when the game updates — guard it defensively.

console.log('[lou-ui-mod-template] loaded');

// --- Example 1: react to a gameplay event -------------------------------------------------------
// The engine exposes an `engine` event bus in the UI context. Event names are PATTERN (confirm
// against base-standard UI scripts). Wrapped in try/catch so a wrong name can't hard-crash the UI.
try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-mod-template] a player turn started');
		});
	}
} catch (e) {
	console.warn('[lou-ui-mod-template] event hook failed:', e);
}

// --- Example 2: patch a base-game UI module -----------------------------------------------------
// Import the real module path from base-standard/core and wrap a method. Example shape only;
// replace with the actual module + method you want to extend. UNCERTAIN: exact module paths vary by
// game version — find them under /base-standard/ui/ or /core/ui/.
//
// import SomePanel from '/base-standard/ui/some-panel/some-panel.js';
// const _orig = SomePanel.prototype.render;
// SomePanel.prototype.render = function (...args) {
// 	const result = _orig.apply(this, args);
// 	// ...augment the rendered panel here...
// 	return result;
// };
