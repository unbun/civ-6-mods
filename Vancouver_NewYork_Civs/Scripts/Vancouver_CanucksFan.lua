-- Vancouver Canucks Fan - Riot Mechanic
-- Every 5 turns: pillages current tile OR damages garrisoned city

print("Loading Vancouver Canucks Fan script...")

-- =============================================================================
-- CONSTANTS
-- =============================================================================
local UNIT_CANUCKS_FAN = GameInfo.Units["UNIT_VANCOUVER_CANUCKS_FAN"].Index
local RIOT_INTERVAL = 5  -- Every 5 turns
local CITY_DAMAGE = 10   -- Damage dealt to garrisoned city

-- =============================================================================
-- EVENT: Player Turn Started
-- Check all Canucks Fans and trigger riots on interval turns
-- =============================================================================
function OnPlayerTurnStarted(playerID)
	local currentTurn = Game.GetCurrentGameTurn()

	-- Only trigger on every 5th turn
	if currentTurn % RIOT_INTERVAL ~= 0 then
		return
	end

	-- Get the player
	local player = Players[playerID]
	if player == nil then
		return
	end

	-- Check if this player has Vancouver civilization
	local playerConfig = PlayerConfigurations[playerID]
	local civType = playerConfig:GetCivilizationTypeName()
	if civType ~= "CIVILIZATION_VANCOUVER" then
		return
	end

	-- Iterate through all units
	for _, unit in player:GetUnits():Members() do
		if unit:GetType() == UNIT_CANUCKS_FAN then
			TriggerRiot(playerID, unit)
		end
	end
end

-- =============================================================================
-- FUNCTION: Trigger Riot
-- Either pillage the current tile or damage the garrisoned city
-- =============================================================================
function TriggerRiot(playerID, unit)
	local x = unit:GetX()
	local y = unit:GetY()
	local plot = Map.GetPlot(x, y)

	if plot == nil then
		return
	end

	-- Check if unit is in a city (garrisoned)
	-- Use plot:IsCity() and find the city from the player's cities
	if plot:IsCity() then
		local player = Players[playerID]
		local playerCities = player:GetCities()
		for _, city in playerCities:Members() do
			local cityX, cityY = city:GetX(), city:GetY()
			if cityX == x and cityY == y then
				DamageCity(playerID, city, unit)
				return
			end
		end
	end

	-- Check if tile has a pillageable improvement
	local improvementType = plot:GetImprovementType()
	if improvementType ~= -1 and not plot:IsImprovementPillaged() then
		PillageTile(playerID, plot, unit)
		return
	end

	print("Canucks Fan at (" .. x .. "," .. y .. ") found nothing to riot")
end

-- =============================================================================
-- FUNCTION: Pillage Tile
-- Pillage the improvement on the current tile
-- =============================================================================
function PillageTile(playerID, plot, unit)
	local x = plot:GetX()
	local y = plot:GetY()
	local improvementInfo = GameInfo.Improvements[plot:GetImprovementType()]
	local improvementName = improvementInfo and improvementInfo.ImprovementType or "improvement"

	-- Pillage the improvement
	ImprovementBuilder.SetImprovementPillaged(plot, true)

	print("Canucks Fan pillaged " .. improvementName .. " at (" .. x .. "," .. y .. ")")

	-- Notify the player
	if playerID == Game.GetLocalPlayer() then
		local message = "Canucks Fan riots! Pillaged " .. improvementName
		-- Game.AddWorldViewText(0, message, x, y)
		print(message)
	end
end

-- =============================================================================
-- FUNCTION: Damage City
-- Deal damage to the garrisoned city (damages walls if present, otherwise city center)
-- =============================================================================
function DamageCity(playerID, city, unit)
	local cityName = Locale.Lookup(city:GetName())
	local x, y = city:GetX(), city:GetY()

	-- Get the city's district (city center)
	local cityDistrict = city:GetDistricts():GetDistrict(GameInfo.Districts["DISTRICT_CITY_CENTER"].Index)

	if cityDistrict then
		-- Check for walls first
		local wallDamage = cityDistrict:GetDamage(DefenseTypes.DISTRICT_OUTER)
		local maxWallDamage = cityDistrict:GetMaxDamage(DefenseTypes.DISTRICT_OUTER)

		if maxWallDamage > 0 then
			-- City has walls, damage them
			local newWallDamage = math.min(wallDamage + CITY_DAMAGE, maxWallDamage - 1)
			cityDistrict:SetDamage(DefenseTypes.DISTRICT_OUTER, newWallDamage)
			print("Canucks Fan riots in " .. cityName .. "! Walls take " .. CITY_DAMAGE .. " damage")
		else
			-- No walls, damage city center directly
			local centerDamage = cityDistrict:GetDamage(DefenseTypes.DISTRICT_GARRISON)
			local maxCenterDamage = cityDistrict:GetMaxDamage(DefenseTypes.DISTRICT_GARRISON)
			local newCenterDamage = math.min(centerDamage + CITY_DAMAGE, maxCenterDamage - 1)
			cityDistrict:SetDamage(DefenseTypes.DISTRICT_GARRISON, newCenterDamage)
			print("Canucks Fan riots in " .. cityName .. "! City takes " .. CITY_DAMAGE .. " damage")
		end
	else
		print("Canucks Fan riot failed - could not find city center for " .. cityName)
	end

	-- Notify the player
	if playerID == Game.GetLocalPlayer() then
		local message = "Canucks Fan riots in " .. cityName .. "!"
		print(message)
	end
end

-- =============================================================================
-- Register Event Listeners
-- =============================================================================
GameEvents.PlayerTurnStarted.Add(OnPlayerTurnStarted)

print("Vancouver Canucks Fan script loaded successfully!")
