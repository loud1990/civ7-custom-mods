// Optional model remap on the leader-select screen (needs Izica's Leader Model Changer).
import LeaderSelectModelManager from '/core/ui/shell/leader-select/leader-select-model-manager.js';

LeaderSelectModelManager.modelMap = {
	...LeaderSelectModelManager.modelMap,
	LEADER_MONTEZUMA: 'LEADER_DEFAULT_GAME_ASSET',
};
