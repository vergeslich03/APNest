from typing import TYPE_CHECKING

from test.bases import WorldTestBase

from ..constants import GAME_NAME
from ..items import get_punchcard_item_names, progression_items
from ..world import INWorld

if TYPE_CHECKING:
    from BaseClasses import Location

class INTestBase(WorldTestBase):
    game = GAME_NAME
    world: INWorld

    def test_mission_access_rules(self) -> None:
        with self.subTest("Test mission 03 access"):
            for item in [
                "Punchcard - AP Shell",
                "Punchcard - Powder Charges",
            ]:
                self.assertAccessDependency(
                    ["Mission 03: Liberation"],
                    [[item]],
                    only_check_listed=True,
                )

        with self.subTest("Test mission 06 access"):
            self.assertAccessDependency(
                ["Mission 06: Siege of Cartagena"],
                [
                    [
                        "Punchcard - SMK Shell",
                    ],
                ],
                only_check_listed=True,
            )

        with self.subTest("Test mission 09 access"):
            self.assertAccessDependency(
                ["Mission 09: Dead Reckoning"],
                [
                    [
                        "Punchcard - TEAR Shell",
                    ],
                ],
                only_check_listed=True,
            )

        with self.subTest("Test mission 10 access"):
            self.assertAccessDependency(
                ["Mission 10: Fire on Call"],
                [
                    [
                        "Punchcard - HE Shell",
                    ],
                ],
                only_check_listed=True,
            )

        with self.subTest("Test mission 13 access"):
            for item in [
                "Punchcard - Scout Plane",
                "Punchcard - Emergency Move",
                "Punchcard - Location Report",
                "Punchcard - Spotter",
            ]:
                self.assertAccessDependency(
                    ["Mission 13: Phantom Battery"],
                    [[item]],
                    only_check_listed=True,
                )

        with self.subTest("Test mission 15 access"):
            self.assertAccessDependency(
                ["Mission 15: White Shells"],
                [
                    [
                        "Punchcard - ATMC Shell",
                    ],
                ],
                only_check_listed=True,
            )

    def test_no_punchcard_dupes(self) -> None:
        cards = self.get_items_by_name(get_punchcard_item_names())
        self.assertEqual(len(cards), len(set(cards)))

    def check_progression_placement(self, blocked_tiers: tuple[str, ...]) -> None:
        locations: list[Location] = self.multiworld.get_locations(self.player)

        for location in locations:
            should_allow = not location.name.endswith(blocked_tiers)
            for item in progression_items:
                ap_item = self.world.create_item(item)
                with self.subTest(f"Checking if item '{item}' is allowed in location '{location.name}'"):
                    self.assertEqual(should_allow, location.item_rule(ap_item))
