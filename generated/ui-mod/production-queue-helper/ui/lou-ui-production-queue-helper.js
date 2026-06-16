// Production Queue Helper — Quality-of-life city production queue tools.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-production-queue-helper] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-production-queue-helper] queue helper ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-production-queue-helper] hook failed:', e);
}
