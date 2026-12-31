# IRON NEST: Heavy Turret Simulator

## Where is the options page?

The [player options page for this game](../player-options) contains all the options you need to configure and export a
config file.

## What does randomization do to this game?

In IRON NEST, the Punchcards need to be unlocked by receiving their items.

Certain missions may be locked/invisible until you receive specific items.
See [List of mission prerequisites](#list-of-mission-prerequisites) for the full list.

## What is the goal of IRON NEST when randomized?

You have the choice yourself from these possibilities:

- beating `Mission 15: White Shells`
- getting all medals of a tier (excluding the skirmish missions)
  - medal tier for this goal is set via the options
- getting all endings

## Which items can be in another player's world?

All of the Punchcards, filler items in form of requisition points, powder charges,
spotter reports and location reports as well as some traps:

## What does another player's item look like in IRON NEST?

Since your items are the punchcards, there is no special visual representation of them.

## What happens when I receive an item?

If the item is a punchcard, it will be added to your "deck". From that point onward you can use it normally.

The filler items will "redeem" their respective card (or add requisition points).
For example: `Requisition - Spotter` will trigger the spotter card effect.

As for traps, They will only trigger when in a mission starting with `Mission 03: Liberation`.
Outside a mission or in `Mission 01: Calibration Fire` or `Mission 02: Fire and Light`
the traps will be (re)queued. A list of them can be found [here](#list-of-traps).

I added the two mission exceptions, because you have a predefined magazine of shells, without a way to add more.
They are also missing a few instances in their mission trees for the traps to work.

## List of mission prerequisites

| Mission | Prerequisites |
| --- | --- |
| Mission 03: Liberation | Punchcard - AP Shell, Punchcard - Powder Charges |
| Mission 06: Siege of Cartagena | Punchcard - SMK Shell |
| Mission 09: Dead Reckoning | Punchcard - TEAR Shell|
| Mission 10: Fire on Call| Punchcard - HE Shell|
| Mission 13: Phantom Battery| Punchcard - Scout Plane, Punchcard - Emergency Move, Punchcard - Location Report, Punchcard - Spotter |
| Mission 15: White Shells| Punchcard - ATMC Shell|

## List of Traps

| Name |  |
| --- | --- |
| Emergency Move | Triggers an Emergency Move |
| Magazine Filler | Fills your magazines |
| Sabotage | Disbales the engine and opens a few valves |
| Counter-Battery | Spawns an Artillery and starts a Counter-Battery-Timer |