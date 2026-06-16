// Resource Overlay — Toggleable strategic/luxury resource icons.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-resource-overlay] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-resource-overlay] overlay ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-resource-overlay] hook failed:', e);
}
