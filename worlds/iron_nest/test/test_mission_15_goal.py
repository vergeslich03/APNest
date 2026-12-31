from ..items import filler_items, progression_items, trap_items, utility_items
from ..locations import all_locations
from ..options import Goal, ProgressionMedalGate
from .bases import INTestBase


class TestMission15GoalWithoutMedalsAndTraps(INTestBase):
    options = {
        "goal": Goal.option_mission_15,
        "include_medals": False,
        "traps": False,
    }

    def test_no_traps_in_itempool(self) -> None:
        self.assertListEqual(self.get_items_by_name(trap_items), [])

    def test_no_fillers_in_itempool(self) -> None:
        self.assertListEqual(self.get_items_by_name(filler_items), [])

class TestMission15GoalWithoutMedalsAndWithTraps(INTestBase):
    options = {
        "goal": Goal.option_mission_15,
        "include_medals": False,
        "traps": True,
    }

    def test_exactly_one_trap_in_itempool(self):
        self.assertEqual(len(self.get_items_by_name(trap_items)), 1)

    def test_no_fillers_in_itempool(self) -> None:
        self.assertListEqual(self.get_items_by_name(filler_items), [])

class TestMission15GoalWithMedalsAndWithoutTraps(INTestBase):
    options = {
        "goal": Goal.option_mission_15,
        "include_medals": True,
        "traps": False,
    }

    def test_all_util_included(self):
        self.assertEqual(len(set(self.get_items_by_name(utility_items))), len(utility_items))

    def test_no_traps_in_itempool(self) -> None:
        self.assertListEqual(self.get_items_by_name(trap_items), [])

    def test_filler_in_itempool(self):
        self.assertGreater(len(self.get_items_by_name(filler_items)), 0)

class TestMission15GoalWithMedalsAndTraps(INTestBase):
    options = {
        "goal": Goal.option_mission_15,
        "include_medals": True,
        "traps": True,
        "trap_percentage": 65
    }

    def test_all_util_included(self):
        self.assertEqual(len(set(self.get_items_by_name(utility_items))), len(utility_items))

    def test_correct_trap_amount_in_itempool(self):
        free_locations_after_essentials = len(all_locations) - len(progression_items) - len(utility_items)
        expected_trap_amount = round(free_locations_after_essentials * (self.options["trap_percentage"] / 100))
        self.assertEqual(len(self.get_items_by_name(trap_items)), expected_trap_amount)

    def test_filler_in_itempool(self):
        self.assertGreater(len(self.get_items_by_name(filler_items)), 0)
