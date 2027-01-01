from dataclasses import dataclass

from Options import Choice, DefaultOnToggle, OptionGroup, PerGameCommonOptions, Range, Toggle


class Goal(Choice):
    """
    Choose the goal for your run:

    - **Mission 15:** Complete the mission "White Shells".
    - **All Medals:** Get every medal at the tier chosen in **Medal Tier**.
    - **All Endings:** Get all four endings of the game.
    """
    display_name = "Goal"
    option_mission_15 = 0
    option_all_medals = 1
    option_all_endings = 2
    default = 0

class IncludeMedals(DefaultOnToggle):
    """
    Include medals in the location pool.
    Required for the **All Medals** and **All Endings** goals.
    """
    display_name = "Include Medals"

class MedalTier(Choice):
    """
    The medal tier you need to reach for the **All Medals** goal.
    Has no effect with any other goal.
    The ending medals from Mission 15 are excluded.
    """
    display_name = "Medal Tier"
    option_bronze = 0
    option_silver = 1
    option_gold = 2
    default = 0

class ProgressionMedalGate(Choice):
    """
    The highest medal tier that progression items can be placed behind.
    Only takes effect when **Include Medals** is on.

    - **Bronze:** Only on Bronze medals. Always achievable, easy.
    - **Silver:** On Bronze and Silver medals. A bit harder.
    - **Gold:** On all medals. Very hard.

    Completing a mission can always give a progression item.
    """
    display_name = "Progression Item Medal Gate"
    option_bronze = 0
    option_silver = 1
    option_gold = 2
    default = 0

class Traps(Toggle):
    """
    Include traps in the item pool.

    - **Medals off:** Exactly one trap is added.
    - **Medals on:** The number of traps depends on **Trap Percentage**.
    """
    display_name = "Traps"

class TrapPercentage(Range):
    """
    Percentage of the leftover locations that become traps rather than filler.
    Only used when both **Include Medals** and **Traps** are on.
    """
    display_name = "Trap Percentage"
    range_start = 0
    range_end = 100
    default = 20

class DeathLink(Toggle):
    """
    When you die or fail a mission, everyone else with Death-Link enabled dies too.
    The same goes the other way around.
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
