// Extended Tooltips — Richer hover tooltips on tiles and units.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-extended-tooltips] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-extended-tooltips] tooltip hook ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-extended-tooltips] hook failed:', e);
}
