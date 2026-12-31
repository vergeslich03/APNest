from worlds.AutoWorld import WebWorld

from .options import option_groups, options_presets

class INWebWorld(WebWorld):
    option_groups = option_groups
    options_presets = options_presets

    rich_text_options_doc = True
    theme = "dirt"
    bug_report_page = "https://github.com/vergeslich03/APNest-Client/issues"
    game_info_languages = ["en", "de"]
