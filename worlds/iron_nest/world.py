from collections.abc import Mapping
from typing import Any

from Options import OptionError
from worlds.AutoWorld import World

from . import constants, items, locations, regions, rules, web_world
from . import options as in_options


class INWorld(World):
    """
    IRON NEST: Heavy Turret Simulator is a brutal dieselpunk heavy-artillery game where you dominate the battlefield
    through a colossal war machine. Take map measurements based on the received coordinates, strain the hydraulics,
    and gunlay the cannons to unleash devastating blows.
    """
    game = constants.GAME_NAME

    options_dataclass = in_options.INOptions
    options: in_options.INOptions

    location_name_to_id = locations.all_locations
    item_name_to_id = items.all_items

    web = web_world.INWebWorld()

    def generate_early(self) -> None:
        if not self.options.include_medals and self.options.goal != "mission_15":
            raise OptionError(
                f"{self.player_name}: goal '{self.options.goal.current_key}' requires medal locations to be enabled. "
                f"However include_medals is off"
            )

    def create_regions(self) -> None:
        regions.build_regions(self)

    def set_rules(self) -> None:
        rules.build_rules(self)

    def create_items(self) -> None:
        items.build_items(self)

    def create_item(self, name: str) -> items.INItem:
        return items.get_item_with_classification(self, name)

    def get_filler_item_name(self) -> str:
        return self.random.choice(list[str](items.filler_items))

    def fill_slot_data(self) -> Mapping[str, Any]:
        return {
            "goal": self.options.goal.current_key,
            "medal_tier": self.options.medal_tier.current_key,
            "death_link": bool(self.options.death_link),
        }
