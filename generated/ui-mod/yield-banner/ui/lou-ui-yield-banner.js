// Yield Banner — Always-on empire yield banner.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-yield-banner] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-yield-banner] updating yield banner');
		});
	}
} catch (e) {
	console.warn('[lou-ui-yield-banner] hook failed:', e);
}
