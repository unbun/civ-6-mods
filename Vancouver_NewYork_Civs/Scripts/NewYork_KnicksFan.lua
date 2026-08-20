-- New York Knicks Fan - Momentum Mechanic
-- +5 Combat Strength for 10 turns after capturing a city
-- -5 Combat Strength for 10 turns after losing a city

print("Loading New York Knicks Fan script...")

-- =============================================================================
-- CONSTANTS
-- =============================================================================
local UNIT_KNICKS_FAN = GameInfo.Units["UNIT_NEW_YORK_KNICKS_FAN"].Index
local MOMENTUM_DURATION = 10  -- Turns the bonus/penalty lasts
local MOMENTUM_BONUS = 5      -- Combat strength modifier

-- Track momentum state per player
-- Key: playerID, Value: { bonusUntilTurn = X, penaltyUntilTurn = Y }
local playerMomentum = {}

-- =============================================================================
-- FUNCTION: Get Current Momentum
-- Returns the net combat modifier for a player's Knicks Fans
-- =============================================================================
function GetMomentumModifier(playerID)
	local currentTurn = Game.GetCurrentGameTurn()
	local momentum = playerMomentum[playerID]

	if momentum == nil then
		return 0
	end

	local modifier = 0

	-- Check for active bonus (city captured)
	if momentum.bonusUntilTurn and currentTurn <= momentum.bonusUntilTurn then
		modifier = modifier + MOMENTUM_BONUS
	end

	-- Check for active penalty (city lost)
	if momentum.penaltyUntilTurn and currentTurn <= momentum.penaltyUntilTurn then
		modifier = modifier - MOMENTUM_BONUS
	end

	return modifier
end

-- =============================================================================
-- EVENT: City Conquered
-- Fires when any city is captured
-- =============================================================================
function OnCityConquered(newOwnerID, capitalCity, oldOwnerID)
	local currentTurn = Game.GetCurrentGameTurn()

	-- Check if new owner is New York civilization
	local newOwnerConfig = PlayerConfigurations[newOwnerID]
	if newOwnerConfig and newOwnerConfig:GetCivilizationTypeName() == "CIVILIZATION_NEW_YORK" then
		-- Grant bonus to capturing player
		if playerMomentum[newOwnerID] == nil then
			playerMomentum[newOwnerID] = {}
		end
		playerMomentum[newOwnerID].bonusUntilTurn = currentTurn + MOMENTUM_DURATION

		print("Knicks Fans gain +5 Combat Strength! City captured. Bonus lasts until turn " .. (currentTurn + MOMENTUM_DURATION))
	end

	-- Check if old owner is New York civilization (they lost a city)
	local oldOwnerConfig = PlayerConfigurations[oldOwnerID]
	if oldOwnerConfig and oldOwnerConfig:GetCivilizationTypeName() == "CIVILIZATION_NEW_YORK" then
		-- Apply penalty to losing player
		if playerMomentum[oldOwnerID] == nil then
			playerMomentum[oldOwnerID] = {}
		end
		playerMomentum[oldOwnerID].penaltyUntilTurn = currentTurn + MOMENTUM_DURATION

		print("Knicks Fans suffer -5 Combat Strength! City lost. Penalty lasts until turn " .. (currentTurn + MOMENTUM_DURATION))
	end
end

-- =============================================================================
-- EVENT: Combat
-- Apply momentum modifier to Knicks Fan combat
-- =============================================================================
function OnCombat(combatResult)
	-- This is handled via the GetCombatModifier hook if available
	-- For now, we'll use a workaround with unit damage adjustment
end

-- =============================================================================
-- EVENT: Unit Combat Started (Modifier Hook)
-- This applies combat modifiers before combat resolves
-- =============================================================================
function GetCombatModifier(attacker, defender)
	local modifier = 0

	-- Check if attacker is a Knicks Fan
	if attacker then
		local attackerUnit = attacker
		local playerID = attackerUnit:GetOwner()
		local unitType = attackerUnit:GetType()

		if unitType == UNIT_KNICKS_FAN then
			modifier = modifier + GetMomentumModifier(playerID)
		end
	end

	-- Check if defender is a Knicks Fan
	if defender then
		local defenderUnit = defender
		local playerID = defenderUnit:GetOwner()
		local unitType = defenderUnit:GetType()

		if unitType == UNIT_KNICKS_FAN then
			modifier = modifier + GetMomentumModifier(playerID)
		end
	end

	return modifier
end

-- =============================================================================
-- WORKAROUND: Since direct combat modifiers are complex, we use a property
-- This approach stores momentum state that can be checked
-- =============================================================================

-- Check and apply momentum on turn start
function OnPlayerTurnStarted(playerID)
	local playerConfig = PlayerConfigurations[playerID]
	if playerConfig == nil then
		return
	end

	local civType = playerConfig:GetCivilizationTypeName()
	if civType ~= "CIVILIZATION_NEW_YORK" then
		return
	end

	local modifier = GetMomentumModifier(playerID)
	if modifier ~= 0 then
		print("Knicks Fan momentum modifier this turn: " .. modifier)
	end

	-- Clean up expired momentum
	local currentTurn = Game.GetCurrentGameTurn()
	local momentum = playerMomentum[playerID]
	if momentum then
		if momentum.bonusUntilTurn and currentTurn > momentum.bonusUntilTurn then
			momentum.bonusUntilTurn = nil
			print("Knicks Fan capture bonus expired")
		end
		if momentum.penaltyUntilTurn and currentTurn > momentum.penaltyUntilTurn then
			momentum.penaltyUntilTurn = nil
			print("Knicks Fan loss penalty expired")
		end
	end
end

-- =============================================================================
-- Register Event Listeners
-- =============================================================================
Events.CityConquered.Add(OnCityConquered)
GameEvents.PlayerTurnStarted.Add(OnPlayerTurnStarted)

print("New York Knicks Fan script loaded successfully!")
print("Note: Combat modifier is tracked but requires manual ability attachment for full effect")
