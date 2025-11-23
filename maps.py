# MAPS
# Map file structure:
# width height sky_filename bg_char bgcolor r g b\n array of data (chars\n * height)
# "u", "d", "l", "r" - player pos and angle (up, down, left, right on map)
# " " or ac.MAP_AUX_EMPTY - for free cell
# "1" - "9" - for name of walls "sm1.asc" ?
# "#", "@", "O" etc. - for no sprite walls (ac.MAP_NOSPRITE_WALL_LIST)

import array as ar
import aux_consts as ac
import asciiart as aa
import math as m


class Map:
    def __init__(self, map_filename: str) -> None:
        '''
        Init
        '''
        self.map_filename: str = map_filename
        self.map: ar.array[int]
        self.sky_filename: str = ""
        self.sky: aa.AsciiArt
        self.bg_char: int = ord(ac.MAP_DEF_BGCHAR)
        self.bg_color: tuple[int, int, int]
        self.width: int = 0
        self.height: int = 0
        self.init_player_x: float = 1.5  # +0.5 for middle of cell
        self.init_player_y: float = 1.5
        self.init_player_a: float = m.pi / 2.0  # down on map
        self.load_map()

    def load_map(self) -> None:
        '''
        Load map
        '''
        with open(self.map_filename, "r") as f:
            s = f.readline()
            self.width = int(s.split()[0])
            self.height = int(s.split()[1])
            self.sky_filename = str(s.split()[2])
            self.bg_char = ord(str(s.split()[3]))
            self.bg_color = (int(s.split()[4]), int(s.split()[5]), int(s.split()[6]))
            self.sky = aa.AsciiArt(self.sky_filename)
            self.map = ar.array("B", bytes(self.width * self.height))
            for row in range(0, self.height):
                s = f.readline()
                for col in range(0, self.width):
                    ch = s[col]
                    if ch == " " or ch == ac.MAP_AUX_EMPTY:
                        self.map[row * self.width + col] = 0
                    elif ch == "u":
                        self.map[row * self.width + col] = 0
                        self.init_player_x = col + 0.5
                        self.init_player_y = row + 0.5
                        self.init_player_a = m.pi / 2.0 * 3.0
                    elif ch == "d":
                        self.map[row * self.width + col] = 0
                        self.init_player_x = col + 0.5
                        self.init_player_y = row + 0.5
                        self.init_player_a = m.pi / 2.0
                    elif ch == "l":
                        self.map[row * self.width + col] = 0
                        self.init_player_x = col + 0.5
                        self.init_player_y = row + 0.5
                        self.init_player_a = 0.0
                    elif ch == "r":
                        self.map[row * self.width + col] = 0
                        self.init_player_x = col + 0.5
                        self.init_player_y = row + 0.5
                        self.init_player_a = m.pi
                    else:
                        self.map[row * self.width + col] = ord(ch)

    def get_cell(self, x: float, y: float) -> int:
        '''
        Return cell or -1 if out of bounds
        x,y - floats coz int(-0.1) = 0
        '''
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.map[int(y) * self.width + int(x)]
        else:
            return -1
