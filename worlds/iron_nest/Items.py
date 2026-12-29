from BaseClasses import Item

class INItem(Item):
    game: str = "IRON NEST: Heavy Turret Simulator"

# ID specs
# 914XYYY
# 914 --> Game
# X --> Type (0: progression, 1: utility, 2: filler, 3: traps)
# YYY --> Item

progression_items = {
    "Punchcard - AP Shell": 9140001,
    "Punchcard - HE Shell": 9140002,
    "Punchcard - SMK Shell": 9140003,
    "Punchcard - TEAR Shell": 9140004,
    "Punchcard - ATMC Shell": 9140005,
    "Punchcard - Powder Charges": 9140006,
    "Punchcard - Scout Plane": 9140007,
    "Punchcard - Emergency Move": 9140008,
    "Punchcard - Location Report": 9140009,
}

utility_items = {
    "Punchcard - Spotter": 9141001,
    "Punchcard - STAR Shell": 9141002,
    "Punchcard - INCN Shell": 9141003,
    "Punchcard - HCHE Shell": 9141004,
    "Punchcard - DRIL Shell": 9141005,
    "Punchcard - LE Shell": 9141006,
    "Punchcard - PHGN Shell": 9141007,
    "Punchcard - WP Shell": 9141008,
    "Punchcard - PCLM Shell": 9141009,
    "Punchcard - APHE Shell": 9141010,
    "Punchcard - FLCH Shell": 9141011,
    "Punchcard - PRPG Shell": 9141012,
    "Punchcard - THRM Shell": 9141013,
    "Punchcard - CYAN Shell": 9141014,
    "Punchcard - EQKE Shell": 9141015,
}

filler_items = {
    "Requisition - Powder Charges": 9142001,
    "Requisition - Requisition Points": 9142002,
    "Requisition - Spotter": 9142003,
    "Requisition - Location Report": 9142004,
}

trap_items = {
    "Trap - Emergency Move": 9143001,
    "Trap - Magazine Filler": 9143002,
    "Trap - Sabotage": 9143003,
    "Trap - Counter-Battery": 9143004,
}

support_items = {
    "Punchcard - Spotter",
}

demoted_cards = set(utility_items) - support_items

all_items = {
    **progression_items,
    **utility_items,
    **filler_items,
    **trap_items,
}
