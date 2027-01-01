from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from .options import option_groups, options_presets


class INWebWorld(WebWorld):
    option_groups = option_groups
    options_presets = options_presets

    rich_text_options_doc = True
    theme = "dirt"
    bug_report_page = "https://github.com/vergeslich03/APNest-Client/issues"
    game_info_languages = ["en", "de"]

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up IRON NEST for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["vergeslich03"],
    )

    setup_de = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up IRON NEST for MultiWorld.",
        "Deutsch",
        "setup_de.md",
        "setup/de",
        ["vergeslich03"],
    )

    tutorials = [setup_en, setup_de]
