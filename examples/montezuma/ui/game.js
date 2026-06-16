// Optional model remap (needs Izica's Leader Model Changer). Without it, Montezuma uses the
// generic fallback model — still fully playable. UNCERTAIN: valid asset names; test in-game.
import LeaderModelManager from '/base-standard/ui/diplomacy/leader-model-manager.js';

LeaderModelManager.modelMap = {
	...LeaderModelManager.modelMap,
	LEADER_MONTEZUMA: 'LEADER_DEFAULT_GAME_ASSET',
};
