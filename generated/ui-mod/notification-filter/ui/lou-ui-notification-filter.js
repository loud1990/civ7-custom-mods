// Notification Filter — Filter and group end-of-turn notifications.
// PATTERN: UIScripts injection is verified; specific event names / module paths are
// version-dependent (UNCERTAIN). Guard hooks defensively and test in-game.

console.log('[lou-ui-notification-filter] loaded');

try {
	if (typeof engine !== 'undefined' && engine.on) {
		engine.on('PlayerTurnActivated', () => {
			console.log('[lou-ui-notification-filter] filter ready');
		});
	}
} catch (e) {
	console.warn('[lou-ui-notification-filter] hook failed:', e);
}
