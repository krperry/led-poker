"""Draws LED Poker: the pocket game, and a table with cards of light."""
import pygame

from cards import card
from device import CYAN, GREY
from panel import BLACK, RED, WHITE, YELLOW
from vfd import Pocket

KEYS = {"fold": pygame.K_f, "check": pygame.K_c, "call": pygame.K_c,
        "bet": pygame.K_b, "raise": pygame.K_b}


class Board(Pocket):
    CASE, TRIM = (26, 46, 40), (120, 190, 160)
    BODY, INK = (52, 50, 56), (236, 234, 226)

    def poker(self, surface, others, board, hand, mine_up, at, marked, pot,
              actions, kind, folded) -> None:
        wide = 1080 // max(1, len(others))
        for i, (name, down, up, stack, out, now, bet) in enumerate(others):
            x = 60 + i * wide
            words = f"{name}  {stack}" + "  FOLDED" * out + (
                f"  bet {bet}" if bet else "")
            self.text(surface, words, (x + wide // 2, 152), 22,
                      YELLOW if now else GREY if out else WHITE)
            if not out:
                self.row(surface, (x + 8, 172, wide - 16, 100), [*down, *up],
                         wide=min(72, wide // 5), high=100)
        self.window(surface, (1090, 322), "POT", f"{pot:>3}", 20)
        if board:
            self.row(surface, (330, 316, 540, 124), board, wide=88, high=124)
        if folded:
            self.text(surface, "YOU FOLDED", (600, 500), 26, GREY)
        else:
            self.row(surface, (120 if mine_up else 300, 470,
                               480 if mine_up else 600, 130), hand, at,
                     marked, 88, 130)
            self.row(surface, (640, 470, 440, 130), mine_up, wide=88,
                     high=130)
            if kind:
                self.text(surface, kind[0].upper(), (150, 386), 22, YELLOW)
        gap = 1080 // max(1, len(actions))
        for i, action in enumerate(actions):
            self.key(surface, (68 + i * gap, 624, gap - 20, 52),
                     action.upper(), KEYS[action], size=24)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (26, 60, 50), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for place, short in enumerate(("AS", "AH", "AD", "AC")):
        one = card(short)
        center = 310 + place % 2 * 400, 310 + place // 2 * 400
        board.pip(big, one.suit, center, 130,
                  RED if one.suit in "HD" else CYAN)
