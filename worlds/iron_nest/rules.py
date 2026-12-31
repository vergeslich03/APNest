from typing import TYPE_CHECKING

from BaseClasses import MultiWorld, Region
from rule_builder.rules import CanReachLocation, HasAll
from worlds.generic.Rules import add_item_rule

if TYPE_CHECKING:
    from .world import INWorld

MISSION_PREREQUISITES: dict[str, list[str]] = {
    "Mission 03: Liberation": [
        "Punchcard - AP Shell",
        "Punchcard - Powder Charges",
    ],
    "Mission 06: Siege of Cartagena": [
        "Punchcard - SMK Shell",
    ],
    "Mission 09: Dead Reckoning": [
        "Punchcard - TEAR Shell",
    ],
    "Mission 10: Fire on Call": [
        "Punchcard - HE Shell",
    ],
    "Mission 13: Phantom Battery": [
        "Punchcard - Scout Plane",
        "Punchcard - Emergency Move",
        "Punchcard - Location Report",
        "Punchcard - Spotter",
    ],
    "Mission 15: White Shells": [
        "Punchcard - ATMC Shell",
    ],
}

GATE_BLOCKED_TIERS: dict[str, tuple[str, ...]] = {
    "bronze": ("Silver", "Gold"),
    "silver": ("Gold",),
    "gold": (),
}

def build_rules(world: "INWorld") -> None:
    multiworld: MultiWorld = world.multiworld

    for region_name, prerequisites in MISSION_PREREQUISITES.items():
        region: Region = multiworld.get_region(region_name, world.player)
        world.set_rule(region.entrances[0], HasAll(*prerequisites))

    world.set_completion_rule(CanReachLocation("Mission 15: White Shells"))

    if world.options.include_medals:
        blocked: tuple[str, ...] = GATE_BLOCKED_TIERS[world.options.progression_medal_gate.current_key]
        for location in multiworld.get_locations(world.player):
            if location.name.endswith(blocked):
                add_item_rule(location, lambda item: not item.advancement)
