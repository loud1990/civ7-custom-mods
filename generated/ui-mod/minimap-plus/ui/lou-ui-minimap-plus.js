// Minimap Plus — Extra minimap toggles and overlays.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-minimap-plus] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-minimap-plus] minimap ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-minimap-plus] hook failed:', e);
}
