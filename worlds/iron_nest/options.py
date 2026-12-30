from dataclasses import dataclass

from Options import Choice, DefaultOnToggle, OptionGroup, PerGameCommonOptions, Range, Toggle


class Goal(Choice):
    """
    Choose the goal for your run:
    - Mission 15: Complete mission 'White Shells'
    - All Medals: Get all Medals of a defined tier selected later (Bronze/Silver/Gold)
    - All Endings: Get all four endings of the game
    """
    display_name = "Goal"
    option_mission_15 = 0
    option_all_medals = 1
    option_all_endings = 2
    default = 0

class IncludeMedals(DefaultOnToggle):
    """
    Include medals in the location pool -- required for 'All Medals' and 'All Endings' goals
    """
    display_name = "Include Medals"

class MedalTier(Choice):
    """
    Medal Tier for the 'All Medals' Goal
    """
    display_name = "Medal Tier"
    option_bronze = 0
    option_silver = 1
    option_gold = 2
    default = 0

class ProgressionMedalGate(Choice):
    """
    Maximum Tier behind which Progression items can be placed.
    Needs 'Include Medals' to be on to take effect.
    When set to 'Bronze', progression items will only be put on bronze medal locations. Always Achievable, easy.
    When set to 'Silver', progression items may be put on silver and bronze medal locations. a bit harder.
    When set to 'Gold', progression items may be put on all medal locations. Very hard.
    """
    display_name = "Progression Item Medal Gate"
    option_bronze = 0
    option_silver = 1
    option_gold = 2
    default = 0

class Traps(Toggle):
    """
    Include traps in the item pool.
    With medals off exactly one trap is added; with medals on the free slots are filled
    according to Trap Percentage.
    """
    display_name = "Traps"

class TrapPercentage(Range):
    """
    Share of the leftover locations that become traps rather than filler.
    Only used when medals are included and traps are enabled.
    """
    display_name = "Trap Percentage"
    range_start = 0
    range_end = 100
    default = 20

class DeathLink(Toggle):
    """
    Toggles Death-Link.
    """
    display_name = "Death-Link"

@dataclass
class INOptions(PerGameCommonOptions):
    goal: Goal
    include_medals: IncludeMedals
    medal_tier: MedalTier
    progression_medal_gate: ProgressionMedalGate
    traps: Traps
    trap_percentage: TrapPercentage
    death_link: DeathLink

option_groups = [
    OptionGroup(
        "Game Options",
        [Goal, IncludeMedals, MedalTier, ProgressionMedalGate],
    ),
    OptionGroup(
        "Mean Options",
        [Traps, TrapPercentage, DeathLink],
    ),
]

options_presets = {
    "Castile can keep the medals": {
        "goal": Goal.option_mission_15,
        "include_medals": False,
        "traps": False,
        "death_link": False,
    },
    "My precious (medals)": {
        "goal": Goal.option_all_medals,
        "include_medals": True,
        "medal_tier": MedalTier.option_silver,
        "progression_medal_gate": ProgressionMedalGate.option_silver,
        "traps": False,
        "death_link": False,
    },
    "I like pain": {
        "goal": Goal.option_all_medals,
        "include_medals": True,
        "medal_tier": MedalTier.option_silver,
        "progression_medal_gate": ProgressionMedalGate.option_silver,
        "traps": True,
        "death_link": True,
    },
    "Story mode": {
        "goal": Goal.option_all_endings,
        "include_medals": True,
        "medal_tier": MedalTier.option_bronze,
        "progression_medal_gate": ProgressionMedalGate.option_bronze,
        "traps": False,
        "death_link": False,
    }
}
