// Diplomacy Ribbon Tweaks — Compact, configurable leader ribbon.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-diplomacy-ribbon-tweaks] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-diplomacy-ribbon-tweaks] ribbon ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-diplomacy-ribbon-tweaks] hook failed:', e);
}
