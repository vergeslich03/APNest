from typing import TYPE_CHECKING

from BaseClasses import MultiWorld, Region

from .locations import INLocation, medal_locations, mission_locations
from .options import INOptions

if TYPE_CHECKING:
    from .world import INWorld


def build_regions(world: "INWorld") -> None:
    multiworld: MultiWorld = world.multiworld
    player: int = world.player
    options: INOptions = world.options

    menu_region = Region("Menu", player, multiworld)
    multiworld.regions.append(menu_region)

    previous: Region = menu_region

    for mission_name, mission_id in mission_locations.items():
        region = Region(mission_name, player, multiworld)
        region.locations.append(INLocation(player, mission_name, mission_id, region))

        if options.include_medals:
            for medal_name, medal_id in medal_locations.items():
                if medal_name.startswith(mission_name):
                    region.locations.append(INLocation(player, medal_name, medal_id, region))

        previous.connect(region, mission_name)
        multiworld.regions.append(region)
        previous = region
