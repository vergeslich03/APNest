from test.bases import WorldTestBase

from ..constants import GAME_NAME
from ..world import INWorld


class INTestBase(WorldTestBase):
    game = GAME_NAME
    world: INWorld
