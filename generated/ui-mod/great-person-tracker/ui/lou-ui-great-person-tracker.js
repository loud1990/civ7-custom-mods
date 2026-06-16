// Great Person Tracker — Panel tracking Great Person progress.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-great-person-tracker] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-great-person-tracker] tracking great people');
		});
	}
} catch (e) {
	console.warn('[lou-ui-great-person-tracker] hook failed:', e);
}
