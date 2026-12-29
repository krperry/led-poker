"""The look of the pocket card games of about 1980.

This file is the same in LED Blackjack, LED Poker and LED Gin Rummy. A wide
window shows blue-green cards with a sign for the suit, and below it is a
block of keys, as on a calculator.
"""
import pygame

from cards import Card, CardPanel
from device import CYAN
from panel import BLACK, WHITE

BLINK = "blink"
IVORY, ORANGE, BROWN = (234, 230, 218), (222, 120, 44), (84, 60, 44)


class Pocket(CardPanel):
    BODY = (214, 206, 188)
    INK = (40, 34, 30)

    def pocket(self, surface, name, slots, groups, keys, phase=1) -> None:
        """slots: for each place a Card, "back", a letter, or None. Put it
        in a pair with BLINK to make it blink. groups: (first slot, last
        slot, label). keys: rows of (label, key, colour) or None.
        """
        self.body(surface, (150, 134, 900, 562), self.BODY, WHITE, 36)
        self.text(surface, name, (600, 156), 22,
                  WHITE if self.contrast else self.INK)
        lens = pygame.Rect(180, 196, 840, 150)
        self.lens(surface, lens)
        gap = (lens.w - 30) / len(slots)
        for i, slot in enumerate(slots):
            blink = isinstance(slot, tuple) and not isinstance(slot, Card)
            one = slot[0] if blink else slot
            if one is None or (blink and not phase):
                continue
            x = round(lens.x + 26 + i * gap)
            if one == "back" or isinstance(one, Card):
                self.vfd_card(surface, x, lens.y + 40, one, 28)
            else:
                self.segments(surface, x, lens.y + 40, one, 28, CYAN)
        for first, last, label in groups:
            x = lens.x + 15 + (first + last + 1) / 2 * gap
            self.text(surface, label, (x, 182), 16,
                      WHITE if self.contrast else self.INK)
        rows = len(keys)
        high = 330 // rows
        for y, row in enumerate(keys):
            wide = 800 // len(row)
            for x, key in enumerate(row):
                if key:
                    label, code, color = key
                    self.key(surface, (
                        204 + x * wide, 364 + y * high, wide - 16,
                        high - 16), label, code, color,
                        WHITE if color == BROWN else BLACK, 22)


def number_slots(text: str, count: int) -> list:
    """A number at the right end of the window."""
    return [None if c == " " else c for c in f"{text:>{count}}"[-count:]]
