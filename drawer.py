# DRAWER

import array as ar
import aux_consts as ac
import math as m
import player as p
import maps as ms


class Drawer:
    def __init__(self, gmap: ms.Map, player: p.Player) -> None:
        """
        Init bufs and clear screen
        """
        self.gmap: ms.Map = gmap
        self.player: p.Player = player
        self.buf: ar.array[int] = ar.array("B", bytes(ac.SCREEN_HEIGHT * ac.SCREEN_WIDTH))
        self.cbuf: ar.array[int] = ar.array("B", bytes(ac.SCREEN_HEIGHT * ac.SCREEN_WIDTH * 3))
        print("\x1b[?25l")  # hide cursor
        self.buf_reset()
        self.screen_clear()

    def __del__(self) -> None:
        """
        Reset attributes and show cursor
        """
        print("\x1b[0m\x1b[?25h")

    def buf_rect(self, x: int, y: int, w: int, h: int, ch: int, color: int) -> None:
        """
        Draw rect on buf, rect is cropped if needed
        """
        s1: int = 0
        s3: int = 0
        if x + w <= 0 or y + h <= 0 or x >= ac.SCREEN_WIDTH or y >= ac.SCREEN_HEIGHT:
            return
        if x < 0:
            w = w + x
            x = 0
        if x + w >= ac.SCREEN_WIDTH:
            w = ac.SCREEN_WIDTH - x
        if y < 0:
            h = h + y
            y = 0
        if y + h >= ac.SCREEN_HEIGHT:
            h = ac.SCREEN_HEIGHT - y
        for row in range(y, y + h):
            for col in range(x, x + w):
                s1 = row * ac.SCREEN_WIDTH + col
                s3 = s1 * 3
                self.buf[s1] = ch
                self.cbuf[s3] = color
                self.cbuf[s3 + 1] = color
                self.cbuf[s3 + 2] = color

    def buf_zero(self) -> None:
        """
        Zeroes buf and colorbuf
        """
        for i in range(0, ac.SCREEN_WIDTH * ac.SCREEN_HEIGHT):
            self.buf[i] = 0
            self.cbuf[i * 3] = 0
            self.cbuf[i * 3 + 1] = 0
            self.cbuf[i * 3 + 2] = 0

    def buf_reset(self) -> None:
        """
        Resets buf and colorbuf
        """
        shift: int = int(self.gmap.sky.width / m.tau * self.player.a)  # shift of sky ~ angle of player
        s1: int = 0
        s13: int = 0
        s2: int = 0
        s23: int = 0
        for y in range(0, ac.SCREEN_HEIGHT // 2):
            for x in range(ac.SCREEN_WIDTH):
                s1 = y * ac.SCREEN_WIDTH + x
                s13 = s1 * 3
                s2 = y * self.gmap.sky.width + (x + shift) % self.gmap.sky.width
                s23 = s2 * 3
                self.buf[s1] = self.gmap.sky.buf[s2]
                self.cbuf[s13] = self.gmap.sky.cbuf[s23]
                self.cbuf[s13 + 1] = self.gmap.sky.cbuf[s23 + 1]
                self.cbuf[s13 + 2] = self.gmap.sky.cbuf[s23 + 2]
        for y in range(ac.SCREEN_HEIGHT // 2, ac.SCREEN_HEIGHT):
            for x in range(ac.SCREEN_WIDTH):
                s1 = y * ac.SCREEN_WIDTH + x
                s13 = s1 * 3
                self.buf[s1] = self.gmap.bg_char
                self.cbuf[s13] = self.gmap.bg_color[0]
                self.cbuf[s13 + 1] = self.gmap.bg_color[1]
                self.cbuf[s13 + 2] = self.gmap.bg_color[2]

    def screen_clear(self) -> None:
        """
        Clear terminal
        """
        print("\x1b[2J", end="")
        # print(f"\x1b[1;1H", end="")
        # for _ in range(ac.SCREEN_HEIGHT):
        #     print(" " * ac.SCREEN_WIDTH)

    def screen_draw_buf(self) -> None:
        """
        Draw buf on terminal
        """
        tbuf: list[str] = []
        tbuf.append("\x1b[1;1H")
        s3: int = 0
        for k in range(1, ac.SCREEN_WIDTH * ac.SCREEN_HEIGHT + 1):
            s3 = (k - 1) * 3
            tbuf.append(f"\x1b[38;2;{self.cbuf[s3]};{self.cbuf[s3 + 1]};{self.cbuf[s3 + 2]}m{chr(self.buf[k - 1])}")
            if not k % ac.SCREEN_WIDTH:
                tbuf.append("\n")
        # tbuf.append("\x1b[0m")
        print("".join(tbuf))
        self.buf_reset()

    def screen_draw_info(self, fps: int, str_info: str, b_info: bool) -> None:
        """
        Draw fps/hp/info on terminal after SCREEN_HEIGHT
        """
        tstr = (
            f"\x1b[{ac.SCREEN_HEIGHT + 1};1H\x1b[38;2;{30};{30};{220}mfps: {fps:4} "
            # f"\x1b[38;2;{220};{30};{30}mhp: {self.game.player.hp:2} "
            # fix
            f"\x1b[0m{str_info if b_info else ' ' * (ac.SCREEN_WIDTH - len(str_info))}"
        )
        print(tstr, end="")

    def screen_draw_map2d(self) -> None:
        """
        Draw map 2D on terminal
        """
        for row in range(0, self.gmap.height):
            for col in range(0, self.gmap.width):
                ch: int = self.gmap.map[row * self.gmap.width + col]
                print(f"{chr(ch) if ch else ' '}", end="")
            print()

    def screen_draw_player2d(self) -> None:
        """
        Draw player [X] 2D on terminal
        """
        x: int
        y: int
        x, y = self.player.map_pos()
        print(f"\x1b[{y + 1};{x + 1}H\x1b[32m", end="")
        print("X\x1b[0m", end="")
