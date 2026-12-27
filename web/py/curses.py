"""The part of curses that the two viewers use, drawn to a grid in the page.

The page owns the pixels. This module keeps the character cells and sends the
rows that changed. ``getch`` and ``getstr`` are coroutines because a page cannot
block; ``web_main`` adds the matching ``await`` when it loads a viewer.
"""

import json
import unicodedata

import glyph_host

COLORS = 256
COLOR_PAIRS = 256
(COLOR_BLACK, COLOR_RED, COLOR_GREEN, COLOR_YELLOW,
 COLOR_BLUE, COLOR_MAGENTA, COLOR_CYAN, COLOR_WHITE) = range(8)
A_NORMAL = 0
A_REVERSE = 1 << 18
A_BOLD = 1 << 21
KEY_DOWN, KEY_UP, KEY_LEFT, KEY_RIGHT, KEY_HOME, KEY_BACKSPACE = range(258, 264)
KEY_NPAGE, KEY_PPAGE, KEY_ENTER, KEY_END, KEY_RESIZE = 338, 339, 343, 360, 410

DEFAULT_FG, DEFAULT_BG = 252, -1

_pairs = {0: (DEFAULT_FG, DEFAULT_BG)}
_echo = False
_cursor = 0
_program = None


class error(Exception):
    pass


def start_color():
    pass


def use_default_colors():
    pass


def init_pair(number, fg, bg):
    _pairs[number] = (DEFAULT_FG if fg < 0 else fg, bg)


def color_pair(number):
    return number << 8


def echo():
    global _echo
    _echo = True


def noecho():
    global _echo
    _echo = False


def curs_set(visibility):
    global _cursor
    previous, _cursor = _cursor, visibility
    return previous


def wrapper(func, *args):
    """Remember the program. web_main awaits it after main() returns."""
    global _program
    _program = (func, args)


def take_program():
    global _program
    program, _program = _program, None
    return program


def _cells(text):
    """Split text into (string, columns) the way a terminal places it."""
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            yield "^", 1
            yield chr(code ^ 64), 1
        elif unicodedata.category(ch) in ("Mn", "Me", "Cf") and code != 0xAD:
            yield ch, 0
        else:
            yield ch, 2 if unicodedata.east_asian_width(ch) in "WF" else 1


class Window:
    def __init__(self, rows, cols):
        self._timeout = -1
        self._y = self._x = 0
        self.resize(rows, cols)

    def resize(self, rows, cols):
        self._rows, self._cols = rows, cols
        self._sent = [None] * rows
        self.erase()

    def getmaxyx(self):
        return self._rows, self._cols

    def keypad(self, flag):
        pass

    def timeout(self, delay):
        self._timeout = delay

    def move(self, y, x):
        if not (0 <= y < self._rows and 0 <= x < self._cols):
            raise error("move")
        self._y, self._x = y, x

    def erase(self):
        self._text = [[" "] * self._cols for _ in range(self._rows)]
        self._attr = [[0] * self._cols for _ in range(self._rows)]
        self._y = self._x = 0

    def _clear_cell(self, y, x):
        """Overwriting half of a wide character removes the whole character."""
        row = self._text[y]
        if row[x] == "" and x:
            row[x - 1] = row[x] = " "
        elif x + 1 < self._cols and row[x + 1] == "":
            row[x + 1] = " "

    def addstr(self, y, x, text, attr=0):
        self.move(y, x)
        for ch, width in _cells(text):
            if width == 0:
                if self._x:
                    at = self._x - 1
                    if self._text[self._y][at] == "" and at:
                        at -= 1
                    self._text[self._y][at] += ch
                continue
            if self._x + width > self._cols:
                if self._y + 1 >= self._rows:
                    raise error("addstr")
                self._y, self._x = self._y + 1, 0
            for offset in range(width):
                self._clear_cell(self._y, self._x + offset)
                self._text[self._y][self._x + offset] = "" if offset else ch
                self._attr[self._y][self._x + offset] = attr
            self._x += width
        if self._x >= self._cols:
            if self._y + 1 >= self._rows:
                self._x = self._cols - 1
                raise error("addstr")
            self._y, self._x = self._y + 1, 0

    def refresh(self):
        changed = {}
        for y in range(self._rows):
            row = (self._text[y], self._attr[y])
            if row == self._sent[y]:
                continue
            self._sent[y] = (row[0][:], row[1][:])
            runs = []
            for attr in row[1]:
                if runs and runs[-1][0] == attr:
                    runs[-1][1] += 1
                else:
                    runs.append([attr, 1])
            colors = []
            for attr, count in runs:
                fg, bg = _pairs.get(attr >> 8 & 255, _pairs[0])
                colors.append([count, bg, fg] if attr & A_REVERSE else [count, fg, bg])
            changed[y] = ["\t".join(row[0]), colors]
        cursor = [self._y, self._x] if _cursor else None
        glyph_host.draw(json.dumps({"rows": changed, "cursor": cursor}))

    async def getch(self):
        self.refresh()
        key = await glyph_host.nextKey(self._timeout)
        if key == KEY_RESIZE:
            self.resize(glyph_host.rows, glyph_host.cols)
        # A terminal sends other characters as UTF-8 bytes. No viewer key uses them.
        return chr(-key).encode()[0] if key < -1 else key

    async def getstr(self, y, x, limit=1023):
        typed = []
        while True:
            self.addstr(y, x, " " * min(limit, self._cols - x - 1))
            if _echo:
                self.addstr(y, x, "".join(typed))
            else:
                self.move(y, x)
            self.refresh()
            key = await glyph_host.nextKey(-1)
            if key in (10, 13, KEY_ENTER):
                return "".join(typed).encode()
            if key == KEY_RESIZE:
                self.resize(glyph_host.rows, glyph_host.cols)
                return b""
            if key in (8, 127, KEY_BACKSPACE, KEY_LEFT):
                typed = typed[:-1]
            elif (32 <= key < 127 or key < -1) and len(typed) < limit:
                typed.append(chr(abs(key)))
