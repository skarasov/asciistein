# KEYBOARD
# In linux user must be elevated to access kbd events
# In windows captures "global" keboard, see GetAsyncKeyState()
# Can add additional key_id + KEYS: {key_id: (name, win_code, linux_code)}

import os
import aux_consts as ac
if os.name == "nt":
    import msvcrt
    import ctypes
else:
    import array
    import fcntl
    from typing import TextIO

# key_id
K_NAK: int = 0
K_0: int = 1
K_1: int = 2
K_2: int = 3
K_3: int = 4
K_4: int = 5
K_5: int = 6
K_6: int = 7
K_7: int = 8
K_8: int = 9
K_9: int = 10
K_A: int = 11
K_B: int = 12
K_C: int = 13
K_D: int = 14
K_E: int = 15
K_F: int = 16
K_G: int = 17
K_H: int = 18
K_I: int = 19
K_J: int = 20
K_K: int = 21
K_L: int = 22
K_M: int = 23
K_N: int = 24
K_O: int = 25
K_P: int = 26
K_Q: int = 27
K_R: int = 28
K_S: int = 29
K_T: int = 30
K_U: int = 31
K_V: int = 32
K_W: int = 33
K_X: int = 34
K_Y: int = 35
K_Z: int = 36
K_GRAVE: int = 37
K_TAB: int = 38
K_ENTER: int = 39
K_ESC: int = 40
K_SPACEBAR: int = 41

# {key_id: (name, win_code, linux_code)}
KEYS = {
    K_NAK: ("nak", 0, 0),
    K_0: ("0", 0x30, 11),
    K_1: ("1", 0x31, 2),
    K_2: ("2", 0x32, 3),
    K_3: ("3", 0x33, 4),
    K_4: ("4", 0x34, 5),
    K_5: ("5", 0x35, 6),
    K_6: ("6", 0x36, 7),
    K_7: ("7", 0x37, 8),
    K_8: ("8", 0x38, 9),
    K_9: ("9", 0x39, 10),
    K_A: ("a", 0x41, 30),
    K_B: ("b", 0x42, 48),
    K_C: ("c", 0x43, 46),
    K_D: ("d", 0x44, 32),
    K_E: ("e", 0x45, 18),
    K_F: ("f", 0x46, 33),
    K_G: ("g", 0x47, 34),
    K_H: ("h", 0x48, 35),
    K_I: ("i", 0x49, 23),
    K_J: ("j", 0x4a, 36),
    K_K: ("k", 0x4b, 37),
    K_L: ("l", 0x4c, 38),
    K_M: ("m", 0x4d, 50),
    K_N: ("n", 0x4e, 49),
    K_O: ("o", 0x4f, 24),
    K_P: ("p", 0x50, 25),
    K_Q: ("q", 0x51, 16),
    K_R: ("r", 0x52, 19),
    K_S: ("s", 0x53, 31),
    K_T: ("t", 0x54, 20),
    K_U: ("u", 0x55, 22),
    K_V: ("v", 0x56, 47),
    K_W: ("w", 0x57, 17),
    K_X: ("x", 0x58, 45),
    K_Y: ("y", 0x59, 21),
    K_Z: ("z", 0x5a, 44),
    K_GRAVE: ("grave", 0xc0, 41),
    K_TAB: ("tab", 0x09, 15),
    K_ENTER: ("enter", 0x0d, 28),
    K_ESC: ("esc", 0x1b, 1),
    K_SPACEBAR: ("spacebar", 0x20, 57)
}

# bits
Kbit_W: int = 1
Kbit_A: int = 2
Kbit_S: int = 4
Kbit_D: int = 8
Kbit_Q: int = 16
Kbit_E: int = 32

class KB:
    def __init__(self) -> None:
        """
        Init
        """
        if os.name == "nt":
            self.user32: ctypes.WinDLL = ctypes.windll.user32
        else:
            self.kb_state: array.array[int] = array.array("B", bytes(0x2FF // 8 + 1))
            self.evioc_kb_state: int = self.eviocgkey(len(self.kb_state))
            self.kbd: TextIO = open(ac.KBD_DEV, "r")

    def __del__(self) -> None:
        """
        Deinit)
        """
        if os.name == "nt":
            # flush
            while msvcrt.kbhit():
                _ = msvcrt.getwch()
        else:
            self.kbd.close()

    def key_hit(self, key_id : int, b_onehit: bool = False) -> bool:
        """
        Returns True if a key hit
        b_onehit - win, check for one hit
        """
        if os.name == "nt":
            if b_onehit:
                return bool(self.user32.GetAsyncKeyState(KEYS[key_id][1]) & 1)
            else:
                return bool(self.user32.GetAsyncKeyState(KEYS[key_id][1]) & 0x8000)
        else:
            fcntl.ioctl(self.kbd.fileno(), self.evioc_kb_state, self.kb_state)
            return bool(self.kb_state[KEYS[key_id][2] // 8] & (1 << (KEYS[key_id][2] % 8)))

    def eviocgkey(self, l: int) -> int:
        _IOC_NRBITS = 8
        _IOC_TYPEBITS = 8
        _IOC_SIZEBITS = 14
        _IOC_DIRBITS = 2
        _IOC_NRSHIFT = 0
        _IOC_TYPESHIFT = _IOC_NRSHIFT + _IOC_NRBITS
        _IOC_SIZESHIFT = _IOC_TYPESHIFT + _IOC_TYPEBITS
        _IOC_DIRSHIFT = _IOC_SIZESHIFT + _IOC_SIZEBITS
        return (
            ((2) << _IOC_DIRSHIFT)
            | ((0x45) << _IOC_TYPESHIFT)
            | ((0x18) << _IOC_NRSHIFT)
            | ((l) << _IOC_SIZESHIFT)
        )
