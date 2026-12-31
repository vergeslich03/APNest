from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from .constants import GAME_NAME

if TYPE_CHECKING:
    from .world import INWorld


class INItem(Item):
    game: str = GAME_NAME

# ID convention
# 914XYYY
# 914 --> Game
# X --> Type (0: progression, 1: utility, 2: filler, 3: trap)
# YYY --> Item

progression_items: dict[str, int] = {
    "Punchcard - AP Shell": 9140001,
    "Punchcard - HE Shell": 9140002,
    "Punchcard - SMK Shell": 9140003,
    "Punchcard - TEAR Shell": 9140004,
    "Punchcard - ATMC Shell": 9140005,
    "Punchcard - Powder Charges": 9140006,
    "Punchcard - Scout Plane": 9140007,
    "Punchcard - Emergency Move": 9140008,
    "Punchcard - Location Report": 9140009,
    "Punchcard - Spotter": 9140010,
}

utility_items: dict[str, int] = {
    "Punchcard - STAR Shell": 9141001,
    "Punchcard - INCN Shell": 9141002,
    "Punchcard - HCHE Shell": 9141003,
    "Punchcard - DRIL Shell": 9141004,
    "Punchcard - LE Shell": 9141005,
    "Punchcard - PHGN Shell": 9141006,
    "Punchcard - WP Shell": 9141007,
    "Punchcard - PCLM Shell": 9141008,
    "Punchcard - APHE Shell": 9141009,
    "Punchcard - FLCH Shell": 9141010,
    "Punchcard - PRPG Shell": 9141011,
    "Punchcard - THRM Shell": 9141012,
    "Punchcard - CYAN Shell": 9141013,
    "Punchcard - EQKE Shell": 9141014,
}

filler_items: dict[str, int] = {
    "Requisition - Powder Charges": 9142001,
    "Requisition - Requisition Points": 9142002,
    "Requisition - Spotter": 9142003,
    "Requisition - Location Report": 9142004,
}

trap_items: dict[str, int] = {
    "Trap - Emergency Move": 9143001,
    "Trap - Magazine Filler": 9143002,
    "Trap - Sabotage": 9143003,
    "Trap - Counter-Battery": 9143004,
}

all_items: dict[str, int] = {
    **progression_items,
    **utility_items,
    **filler_items,
    **trap_items,
}

def build_items(world: "INWorld") -> None:
    itempool: list[Item] = []
    for item in progression_items.keys():
        itempool.append(world.create_item(item))

    if world.options.include_medals:
        itempool = add_medals_enabled_items(world, itempool)
    else:
         itempool = add_medals_disabled_items(world, itempool)

    world.multiworld.itempool += itempool

def add_medals_enabled_items(world: "INWorld", itempool: list[Item]) -> list[Item]:
    for item in utility_items.keys():
        itempool.append(world.create_item(item))

    unfilled_locations: int = len(world.multiworld.get_unfilled_locations(world.player)) - len(itempool)
    trap_percentage = world.options.trap_percentage
    trap_count: int = 0
    if world.options.traps and trap_percentage > 0:
        trap_count = round(unfilled_locations * (trap_percentage / 100))
    filler_count: int = unfilled_locations - trap_count

    for _ in range(trap_count):
        itempool.append(world.create_item(world.random.choice(list(trap_items.keys()))))

    for _ in range(filler_count):
        itempool.append(world.create_filler())

    return itempool


def add_medals_disabled_items(world: "INWorld", itempool: list[Item]) -> list[Item]:
    if world.options.traps:
        itempool.append(world.create_item(world.random.choice(list[str](trap_items))))

    unfilled_locations: int = len(world.multiworld.get_unfilled_locations(world.player)) - len(itempool)

    for item in world.random.sample(list[str](utility_items), unfilled_locations):
        itempool.append(world.create_item(item))

    return itempool

def get_item_with_classification(world: "INWorld", name: str) -> INItem:
    if name in progression_items:
        return INItem(name, ItemClassification.progression, progression_items[name], world.player)
    if name in utility_items:
        return INItem(name, ItemClassification.useful, utility_items[name], world.player)
    if name in trap_items:
        return INItem(name, ItemClassification.trap, trap_items[name], world.player)

    return INItem(name, ItemClassification.filler, filler_items[name], world.player)

def get_punchcard_item_names() -> list[str]:
    punchcards: list[str] = []
    for item in all_items:
        if item.startswith("Punchcard - "):
            punchcards.append(item)

    return punchcards
