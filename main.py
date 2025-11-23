# MAIN

from time import monotonic_ns
import aux_consts as ac
import kb
import player as p
import maps as ms
import rcaster as rc
import drawer as d


VER = "v0.0a 23/11/25"


class Game:
    def __init__(self) -> None:
        '''
        Init
        '''
        self.start_time_ns: int = monotonic_ns()
        self.cur_time_ns: int = 0
        self.delta_time_ns: int = 1
        self.fps_time_ns: int = 0
        self.frames_count: int = 30
        self.fps: int = 0

        self.b_info: bool = False
        self.str_info: str = VER

        self.keyboard: kb.KB = kb.KB()
        self.keys: int = 0

        self.gmap: ms.Map
        self.player: p.Player
        self.rcaster: rc.RCaster
        self.drawer: d.Drawer
        if ac.SCREEN_HEIGHT % 2:
            raise Exception("SCREEN_HEIGHT must be even!")
        self.new_game()

    def new_game(self) -> None:
        '''
        New game
        '''
        self.gmap = ms.Map("./dat/l1.map")
        # player after map
        self.player = p.Player(self.gmap, self.gmap.init_player_x, self.gmap.init_player_y, self.gmap.init_player_a)
        self.drawer = d.Drawer(self.gmap, self.player)
        self.rcaster = rc.RCaster(self.gmap, self.player, self.drawer)

    def update(self) -> None:
        '''
        Update
        '''
        self.player.update(self.keys, self.delta_time_ns / 1e6)
        self.rcaster.update()

    def draw(self) -> None:
        '''
        Draw
        '''
        self.cur_time_ns = monotonic_ns()
        self.delta_time_ns = self.cur_time_ns - self.start_time_ns
        self.frames_count += 1
        if self.cur_time_ns - self.fps_time_ns >= 1e9:
            self.fps = self.frames_count
            self.frames_count = 0
            self.fps_time_ns = self.cur_time_ns
        self.start_time_ns = self.cur_time_ns
        self.drawer.screen_draw_buf()
        self.drawer.screen_draw_info(self.fps, self.str_info, self.b_info)
        # self.drawer.screen_draw_map2d()  # for 2D
        # self.drawer.screen_draw_player2d()

    def events(self) -> bool:
        '''
        Process kbd events
        '''
        self.keys = 0
        if self.keyboard.key_hit(kb.K_ESC, True):
            return False
        if self.keyboard.key_hit(kb.K_GRAVE, True):
            self.b_info = not self.b_info
        if self.keyboard.key_hit(kb.K_W):
            self.keys |= kb.Kbit_W
        if self.keyboard.key_hit(kb.K_A):
            self.keys |= kb.Kbit_A
        if self.keyboard.key_hit(kb.K_S):
            self.keys |= kb.Kbit_S
        if self.keyboard.key_hit(kb.K_D):
            self.keys |= kb.Kbit_D
        if self.keyboard.key_hit(kb.K_Q):
            self.keys |= kb.Kbit_Q
        if self.keyboard.key_hit(kb.K_E):
            self.keys |= kb.Kbit_E
        return True

    def run(self) -> None:
        '''
        Main cycle
        '''
        while self.events():
            self.update()
            self.draw()


if __name__ == "__main__":
    game = Game()
    game.run()
