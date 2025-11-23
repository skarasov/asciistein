# ASCIIART
# ASC file structure:
# width height\n array of color data ((r, g , b) * width * height)\n array of chars (c * width * height)

import array as ar
import aux_consts as ac


class AsciiArt:
    def __init__(self, filename: str) -> None:
        '''
        Init
        '''
        self.filename: str = filename
        self.width: int = 0
        self.height: int = 0
        self.buf: ar.array[int]
        self.cbuf: ar.array[int]
        self.load()
        if self.width != ac.SCREEN_WIDTH * 2 or self.height != ac.SCREEN_HEIGHT // 2:
            self.resize(ac.SCREEN_WIDTH * 2, ac.SCREEN_HEIGHT // 2)

    def load(self) -> None:
        '''
        Load ascii buf and cbuf from file
        '''
        with open(self.filename, "r") as f:
            tmp_s: str = f.readline()
            self.width = int(tmp_s.split()[0])
            self.height = int(tmp_s.split()[1])
            # colors (r,g,b) * width * height
            tmp_s = f.readline()
            tmp_l: list[str] = tmp_s.split()
            s3: int = 0
            self.cbuf = ar.array("B", bytes(self.width * self.height * 3))
            for row in range(0, self.height):
                for col in range(0, self.width):
                    s3 = (row * self.width + col) * 3
                    self.cbuf[s3] = int(tmp_l[s3])
                    self.cbuf[s3 + 1] = int(tmp_l[s3 + 1])
                    self.cbuf[s3 + 2] = int(tmp_l[s3 + 2])
            # char * width * height
            tmp_s = f.readline()
            self.buf = ar.array("B", bytes(self.width * self.height))
            for row in range(0, self.height):
                for col in range(0, self.width):
                    self.buf[row * self.width + col] = ord(tmp_s[row * self.width + col])

    def resize(self, nw: int, nh: int) -> None:
        '''
        Resize ascii buf and cbuf
        '''
        new_buf: ar.array[int] = ar.array("B", bytes(nw * nh))
        new_cbuf: ar.array[int] = ar.array("B", bytes(nw * nh * 3))
        kx: float = self.width / nw
        ky: float = self.height / nh
        s1: int = 0
        s13: int = 0
        s2: int = 0
        s23: int = 0
        for y in range(nh):
            for x in range(nw):
                s1 = y * nw + x
                s13 = s1 * 3
                s2 = int(y * ky) * self.width + int(x * kx)
                s23 = s2 * 3
                new_buf[s1] = self.buf[s2]
                new_cbuf[s13] = self.cbuf[s23]
                new_cbuf[s13 + 1] = self.cbuf[s23 + 1]
                new_cbuf[s13 + 2] = self.cbuf[s23 + 2]
        del self.buf
        del self.cbuf
        self.buf = new_buf
        self.cbuf = new_cbuf
        self.width = nw
        self.height = nh
