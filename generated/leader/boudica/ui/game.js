// Optional model remap (needs Izica's Leader Model Changer). Fallback model is playable.
import LeaderModelManager from '/base-standard/ui/diplomacy/leader-model-manager.js';

LeaderModelManager.modelMap = {
	...LeaderModelManager.modelMap,
	LEADER_BOUDICA: 'LEADER_DEFAULT_GAME_ASSET',
};
