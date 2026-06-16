// Tech Tree Search — Search box for the tech and culture trees.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-tech-tree-search] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-tech-tree-search] search ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-tech-tree-search] hook failed:', e);
}
