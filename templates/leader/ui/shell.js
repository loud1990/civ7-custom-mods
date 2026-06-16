// Optional: remap the leader model on the leader-select / setup screen (shell scope).
// Requires Izica's Leader Model Changer. Without it, the chooser shows the fallback model.
import LeaderSelectModelManager from '/core/ui/shell/leader-select/leader-select-model-manager.js';

LeaderSelectModelManager.modelMap = {
	...LeaderSelectModelManager.modelMap,
	LEADER_LOU_TEMPLATE: 'LEADER_DEFAULT_GAME_ASSET',
};
