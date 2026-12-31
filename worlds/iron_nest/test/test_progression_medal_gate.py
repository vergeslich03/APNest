from ..options import ProgressionMedalGate
from .bases import INTestBase


class TestProgressionMedalGateBronze(INTestBase):
    options = {
        "include_medals": True,
        "progression_medal_gate": ProgressionMedalGate.option_bronze,
    }

    def test_progression_placement(self):
        blocked_tiers: tuple[str, ...] = ("Silver", "Gold")
        self.check_progression_placement(blocked_tiers)

class TestProgressionMedalGateSilver(INTestBase):
    options = {
        "include_medals": True,
        "progression_medal_gate": ProgressionMedalGate.option_silver,
    }

    def test_progression_placement(self):
        blocked_tiers: tuple[str, ...] = ("Gold",)
        self.check_progression_placement(blocked_tiers)

class TestProgressionMedalGateGold(INTestBase):
    options = {
        "include_medals": True,
        "progression_medal_gate": ProgressionMedalGate.option_gold,
    }

    def test_progression_placement(self):
        blocked_tiers: tuple[str, ...] = ()
        self.check_progression_placement(blocked_tiers)
