// Optional model remap (needs Izica's Leader Model Changer). Fallback model is playable.
import LeaderSelectModelManager from '/core/ui/shell/leader-select/leader-select-model-manager.js';

LeaderSelectModelManager.modelMap = {
	...LeaderSelectModelManager.modelMap,
	LEADER_WU_ZETIAN: 'LEADER_DEFAULT_GAME_ASSET',
};
