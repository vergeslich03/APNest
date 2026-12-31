from ..items import filler_items, trap_items
from ..options import Goal
from .bases import INTestBase


class TestMission15GoalWithoutMedalsAndTraps(INTestBase):
    options = {
        "goal": Goal.option_mission_15,
        "include_medals": False,
        "traps": False,
    }

    def test_mission_03_access(self) -> None:
        for item in [
            "Punchcard - AP Shell",
            "Punchcard - Powder Charges",
        ]:
            self.assertAccessDependency(
                ["Mission 03: Liberation"],
                [[item]],
                only_check_listed=True,
            )

    def test_mission_06_access(self) -> None:
        self.assertAccessDependency(
            ["Mission 06: Siege of Cartagena"],
            [
                [
                    "Punchcard - SMK Shell",
                ],
            ],
            only_check_listed=True,
        )

    def test_mission_09_access(self) -> None:
        self.assertAccessDependency(
            ["Mission 09: Dead Reckoning"],
            [
                [
                    "Punchcard - TEAR Shell",
                ],
            ],
            only_check_listed=True,
        )

    def test_mission_10_access(self) -> None:
        self.assertAccessDependency(
            ["Mission 10: Fire on Call"],
            [
                [
                    "Punchcard - HE Shell",
                ],
            ],
            only_check_listed=True,
        )

    def test_mission_13_access(self) -> None:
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

    def test_mission_15_access(self) -> None:
        self.assertAccessDependency(
            ["Mission 15: White Shells"],
            [
                [
                    "Punchcard - ATMC Shell",
                ],
            ],
            only_check_listed=True,
        )

    def test_no_traps_in_pool(self) -> None:
        self.assertListEqual(self.get_items_by_name(trap_items), [])

    def test_no_fillers_in_pool(self) -> None:
        self.assertListEqual(self.get_items_by_name(filler_items), [])
