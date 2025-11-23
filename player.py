# PLAYER

import aux_consts as ac
import maps as ms
import math as m
import kb


class Player:
    def __init__(self, gmap: ms.Map, ix: float, iy: float, ia: float) -> None:
        '''
        Init
        '''
        self.gmap: ms.Map = gmap
        self.x: float = ix
        self.y: float = iy
        self.a: float = ia

    def move(self, keys: int, delta_time_ms: float) -> None:
        '''
        Move player
        '''
        sin_a: float = m.sin(self.a)
        cos_a: float = m.cos(self.a)
        dx: float = 0.0
        dy: float = 0.0
        speed: float = ac.PLAYER_SPEED * delta_time_ms
        speed_sin: float = speed * sin_a
        speed_cos: float = speed * cos_a
        # fix diagonal movement
        if keys & kb.Kbit_W:
            dx += speed_cos
            dy += speed_sin
        if keys & kb.Kbit_S:
            dx -= speed_cos
            dy -= speed_sin
        if keys & kb.Kbit_Q:
            dx += speed_sin
            dy -= speed_cos
        if keys & kb.Kbit_E:
            dx -= speed_sin
            dy += speed_cos
        if keys & kb.Kbit_A:
            self.a -= ac.PLAYER_ASPEED * delta_time_ms
        if keys & kb.Kbit_D:
            self.a += ac.PLAYER_ASPEED * delta_time_ms
        self.a %= m.tau
        self.check_collision(dx, dy, delta_time_ms)

    def check_collision(self, dx: float, dy: float, delta_time_ms: float) -> None:
        '''
        Check colisions on map
        '''
        scale: float = ac.PLAYER_SIZE_SCALE / delta_time_ms
        if self.gmap.get_cell(self.x + dx * scale, self.y) == 0:
            self.x += dx
        if self.gmap.get_cell(self.x, self.y + dy * scale) == 0:
            self.y += dy

    def update(self, keys: int, delta_time_ms: float) -> None:
        '''
        Update}
        '''
        self.move(keys, delta_time_ms)

    def pos(self) -> tuple[float, float]:
        '''
        Returns float coords of player
        '''
        return self.x, self.y

    def map_pos(self) -> tuple[int, int]:
        '''
        Returns int (map) coords of player
        '''
        return int(self.x), int(self.y)
