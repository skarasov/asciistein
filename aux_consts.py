# AUX AND CONSTS

import math as m


SCREEN_WIDTH: int = 100
SCREEN_HEIGHT: int = 44  # must be even, +1 row (not included in SCREEN_HEIGHT) for fps/hp/info
SCREEN_HEIGHT_WITH_INFO: int = SCREEN_HEIGHT + 1

MAP_AUX_EMPTY = "`"
MAP_DEF_BGCHAR = "."
MAP_NOSPRITE_WALL_LIST = ("@", "#", "$", "%", "O", "X", "*")  # todo

PLAYER_SIZE_SCALE: float = 25.0
PLAYER_SPEED: float = 0.01
PLAYER_ASPEED: float = 0.002

ACCURACY: int = 2
FOV: float = m.pi / 3
HALF_FOV: float = FOV / 2
NUM_RAYS: int = SCREEN_WIDTH // ACCURACY
DELTA_A: float = FOV / NUM_RAYS
MAX_DEPTH: int = 25  # room recomended not bigger then 20 x 20 cells, MAX_DEPTH_CHAR after MAX_DEPTH
MAX_DEPTH_CHAR: int = 126  # ord("~")

SCREEN_DIST: float = SCREEN_WIDTH / 2.0 / m.tan(HALF_FOV)

# /dev/uinput
KBD_DEV: str = "/dev/input/event4"
