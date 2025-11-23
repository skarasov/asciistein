# RCASTER

import aux_consts as ac
import math as m
import maps as ms
import player as p
import drawer as d


class RCaster:
    def __init__(self, gmap: ms.Map, player: p.Player, drawer: d.Drawer) -> None:
        '''
        Init
        '''
        self.gmap: ms.Map = gmap
        self.player: p.Player = player
        self.drawer: d.Drawer = drawer  # todo

    def ray_cast(self) -> None:
        '''
        Raycast}
        '''
        xp: float
        yp: float
        xm: int
        ym: int
        ray_a: float

        xp, yp = self.player.pos()
        xm, ym = self.player.map_pos()
        ray_a = self.player.a - ac.HALF_FOV + 1e-6
        for ray in range(0, ac.NUM_RAYS):
            sin_a: float = m.sin(ray_a)
            cos_a: float = m.cos(ray_a)
            depth: float = ac.MAX_DEPTH
            # hor
            y_hor: float
            dy_hor: float
            y_hor, dy_hor = (ym + 1.0, 1.0) if sin_a > 0.0 else (ym - 1e-6, -1.0)
            depth_hor: float = (y_hor - yp) / sin_a
            x_hor: float = xp + depth_hor * cos_a
            delta_depth_hor: float = dy_hor / sin_a
            dx_hor: float = delta_depth_hor * cos_a
            ch_hor: int = ac.MAX_DEPTH_CHAR
            for _ in range(0, ac.MAX_DEPTH):
                c = self.gmap.get_cell(x_hor, y_hor)
                if c > 0:
                    ch_hor = c
                    break
                x_hor += dx_hor
                y_hor += dy_hor
                depth_hor += delta_depth_hor
            # vert
            x_vert: float
            dx_vert: float
            x_vert, dx_vert = (xm + 1.0, 1.0) if cos_a > 0.0 else (xm - 1e-6, -1.0)
            depth_vert: float = (x_vert - xp) / cos_a
            y_vert: float = yp + depth_vert * sin_a
            delta_depth_vert: float = dx_vert / cos_a
            dy_vert: float = delta_depth_vert * sin_a
            ch_vert: int = ac.MAX_DEPTH_CHAR
            for _ in range(ac.MAX_DEPTH):
                c = self.gmap.get_cell(x_vert, y_vert)
                if c > 0:
                    ch_vert = c
                    break
                x_vert += dx_vert
                y_vert += dy_vert
                depth_vert += delta_depth_vert
            # depth
            if depth_vert < depth_hor:
                ch = ch_vert
                depth = depth_vert
            else:
                ch = ch_hor
                depth = depth_hor
            depth *= m.cos(self.player.a - ray_a)
            proj_height = ac.SCREEN_DIST / (depth + 1e-6)
            # walls
            self.drawer.buf_rect(
                ray * ac.ACCURACY,
                int((ac.SCREEN_HEIGHT - proj_height) // 2),
                ac.ACCURACY,
                int(proj_height),
                ch,
                int((depth - ac.MAX_DEPTH)**2 * 0.4 + 4) if depth < ac.MAX_DEPTH else 4
            )
            ray_a += ac.DELTA_A

    def update(self) -> None:
        '''
        Update}
        '''
        self.ray_cast()
