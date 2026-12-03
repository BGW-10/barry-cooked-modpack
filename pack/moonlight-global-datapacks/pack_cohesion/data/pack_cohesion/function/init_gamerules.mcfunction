# Apply modpack default gamerules once per world without overriding future admin changes.
execute unless data storage pack_cohesion:world_init sleep_percentage_initialized run gamerule playersSleepingPercentage 50
data modify storage pack_cohesion:world_init sleep_percentage_initialized set value 1b
