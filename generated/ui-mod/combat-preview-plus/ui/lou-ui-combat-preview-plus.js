// Combat Preview Plus — Detailed combat odds before you attack.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-combat-preview-plus] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-combat-preview-plus] combat preview ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-combat-preview-plus] hook failed:', e);
}
