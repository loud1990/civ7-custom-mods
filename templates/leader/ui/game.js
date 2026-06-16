// Optional: remap this custom leader to an existing 3D model in the diplomacy/game view.
// Requires a dependency on Izica's Leader Model Changer (see the .modinfo comment).
// Without a remap, the game shows the generic fallback model (still playable).
import LeaderModelManager from '/base-standard/ui/diplomacy/leader-model-manager.js';

// Map LEADER_LOU_TEMPLATE to an existing leader/character model asset.
// UNCERTAIN: valid CHAR_*/asset names — test each value in-game.
LeaderModelManager.modelMap = {
	...LeaderModelManager.modelMap,
	LEADER_LOU_TEMPLATE: 'LEADER_DEFAULT_GAME_ASSET',
};
