"""Poker hands, betting, pots and privacy."""
import random
from itertools import combinations

import pygame
import pytest
from helpers import make_app, run_for

from cardplay import BETWEEN
from cards import cards, new_deck
from game import (BETTING, DRAW, DRAWING, HOLDEM, START, STUD, Poker)
from hands import KINDS, name, value
from main import App
from players import OVER

KINDS_OF = (DRAW, STUD, HOLDEM)
LADDER = ("2S 4H 6D 8C KH", "2S 2H 6D 8C KH", "2S 2H 6D 6C KH",
          "2S 2H 2D 6C KH", "AS 2H 3D 4C 5H", "2S 4S 6S 8S KS",
          "2S 2H 2D KC KH", "2S 2H 2D 2C KH", "AS 2S 3S 4S 5S")


def test_the_ladder_of_hands():
    worth = [value(cards(hand)) for hand in LADDER]
    assert worth == sorted(worth) and [w[0] for w in worth] == [*range(9)]


@pytest.mark.parametrize("better, worse", (
    ("TS JH QD KC AH", "9S TH JD QC KH"), ("2S 3H 4D 5C 6H", LADDER[4]),
    ("KS KH 9D 5C 3H", "KD KC 9S 5H 2H"), ("3S 3H 2D 2C KH", LADDER[1]),
    ("AS QH 9D 5C 3H", "AD JC 9S 5H 4H"),
    ("4S 4H 4D 2C 2H", "3S 3H 3D AC AH"),
    ("9S 9H 9D 9C KH", "9S 9H 9D 9C QH"),
    ("AS 9S 7S 5S 3S", "KD QD JD TD 8D")))
def test_who_is_better(better, worse):
    better, worse = (cards(hand.replace("T", "10")) for hand in (
        better, worse))
    assert value(better) > value(worse)


def test_equal_hands_and_no_wrap():
    assert value(cards("KS KH 9D 5C 3H")) == value(cards("KD KC 9S 5H 3D"))
    assert value(cards("QS KH AD 2C 3H"))[0] == 0


def test_the_best_five_of_seven():
    dice = random.Random(2)
    for _ in range(300):
        seven = new_deck(dice)[:7]
        assert value(seven) == max(value(c) for c in combinations(seven, 5))


def test_every_hand_has_a_name():
    for hand, kind in zip(LADDER, KINDS):
        assert len(name(value(cards(hand)))) > 5, kind
    assert name(value(cards("AS KS QS JS 10S"))) == "a royal flush"


def play(game, dice, hands=60):
    """Everyone plays at random; the rules must hold all the time."""
    total = sum(game.stacks) + game.pot
    for _ in range(hands * 60):
        if game.state == OVER:
            break
        table = [c for h in (*game.hands, *game.up, game.board) for c in h]
        assert len(set(table)) == len(table)
        assert not set(table) & set(game.deck)
        if game.state == BETWEEN:
            assert sum(game.stacks) == total
            assert sum(p[0] for p in game.results) == sum(game.paid)
            game.go_on()
            continue
        assert sum(game.stacks) + game.pot == total
        assert min(game.stacks) >= 0
        seat = game.actor
        if game.state == DRAWING:
            hand = game.hands[seat]
            game.draw(set(dice.sample(hand, dice.randint(0, 5))))
            assert len(game.hands[seat]) == 5
        else:
            assert seat not in game.folded
            game.act(dice.choice([o for o in game.options(seat)
                                  if o != "fold" or dice.random() < 0.3]))


@pytest.mark.parametrize("kind", KINDS_OF)
@pytest.mark.parametrize("count", (2, 3, 4))
def test_tokens_and_cards_are_never_lost(kind, count):
    for seed in range(6):
        game = Poker(kind, "ABCD"[:count], seed)
        play(game, random.Random(seed))


@pytest.mark.parametrize("kind", KINDS_OF)
def test_computers_play_whole_games(kind):
    game = Poker(kind, "ABC", 5, level=0, pace=0.01)
    game.humans = set()
    game.turn(game.actor)
    for _ in range(3000):
        game.update(0.02)
        if game.state == OVER:
            break
        game.go_on()
    assert game.hand_number > 5 and sum(game.stacks) + (
        0 if game.state in (OVER, BETWEEN) else game.pot) == 3 * START


def test_bets_and_raises_are_limited():
    game = Poker(DRAW, "AB", 1)
    assert game.price == 0 and "check" in game.options(game.actor)
    game.act("bet")
    assert game.price == 2
    for price in (4, 6, 8):
        game.act("raise")
        assert game.price == price
    assert game.options(game.actor) == ["fold", "call"]
    game.act("call")
    assert game.state == DRAWING
    game.draw(set())
    game.draw(set())
    game.act("bet")
    assert game.price == 4 and game.pot == 2 + 16 + 4


def test_everybody_checks_then_the_round_ends():
    game = Poker(DRAW, "ABC", 1)
    first = game.actor
    assert first == game.after(game.button)
    for _ in range(3):
        game.act("check")
    assert game.state == DRAWING


def test_a_fold_ends_the_hand_without_showing():
    game = Poker(DRAW, "AB", 1)
    game.act("bet")
    loser = game.actor
    game.act("fold")
    assert game.state == BETWEEN and not game.shown
    assert game.stacks[1 - loser] == START + 1


def test_blinds_heads_up_and_with_three():
    game = Poker(HOLDEM, "AB", 1)
    assert game.actor == game.button     # small blind, acts first
    assert game.street_paid[game.button] == 1
    game.act("call")
    assert game.options(game.actor) == ["check", "raise"]
    game.act("check")
    assert game.street == 1 and len(game.board) == 3
    assert game.actor != game.button     # and last after the flop
    game = Poker(HOLDEM, "ABC", 1)
    assert game.actor == game.button and game.price == 2


def test_stud_bring_in_and_who_speaks_first():
    for seed in range(30):
        game = Poker(STUD, "ABC", seed)
        low = min(range(3), key=lambda s: (
            game.up[s][0].rank, "CDHS".index(game.up[s][0].suit)))
        assert game.street_paid[low] == 1 and game.price == 1
        assert game.actor == game.after(low)
        assert game.raise_to() == 2
        for _ in range(2):
            game.act("call")
        assert game.actor == low         # may still raise
        game.act("check")
        assert game.street == 1
        assert value(game.up[game.actor]) == max(map(value, game.up))
        assert [len(h) for h in game.hands] == [2, 2, 2]


def test_side_pots():
    game = Poker(DRAW, "ABCD", 1)
    game.paid, game.folded = [10, 30, 50, 20], {3}
    assert game.pots() == [(40, [0, 1, 2]), (50, [1, 2]), (20, [2])]


def test_a_shared_pot_with_an_odd_token():
    game = Poker(DRAW, "ABC", 1)
    game.button, game.folded = 0, {0}
    game.paid = [1, 2, 2]
    game.hands[1] = cards("KS KH 9D 5C 3H")
    game.hands[2] = cards("KD KC 9S 5H 3D")
    before = list(game.stacks)
    game.finish()
    assert game.stacks[1] - before[1] == 3 and (
        game.stacks[2] - before[2] == 2)


def test_the_computer_does_not_look():
    """With other hidden cards, the same dice give the same choice."""
    for kind in KINDS_OF:
        choices = set()
        for swap in range(4):
            game = Poker(kind, "AB", 9, level=2)
            seat = 1
            game.actor = seat
            game.need = [seat, *[s for s in game.need if s != seat]]
            hidden = game.hands[0] + game.deck
            random.Random(swap).shuffle(hidden)
            count = len(game.hands[0])
            game.hands[0], game.deck = hidden[:count], hidden[count:]
            game.dice = random.Random(4)
            choices.add(game.chance(seat))
        assert len(choices) == 1


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Opponents", "3")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 4, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


@pytest.mark.parametrize("line", App.GAMES["extended"])
def test_hidden_cards_are_never_told_before_the_showdown(app, line):
    app.start_play(line, 6)
    dice = random.Random(3)
    for _ in range(120):
        g = app.game
        if g.state == OVER:
            break
        if not g.shown:
            hidden = {c.name for h in g.hands[1:] for c in h}
            open_ = {c.name for h in (*g.up, g.board, g.hands[0]) for c in h}
            for key in "htslvr":
                app.key(ord(key))
            told = " ".join(app.spoken)
            assert not [c for c in hidden - open_ if c in told]
        if g.state == BETWEEN:
            app.now.log.clear()
            app.key(pygame.K_RETURN)
            app.spoken.clear()
        elif g.state == DRAWING:
            app.key(pygame.K_SPACE)
            app.key(pygame.K_d)
        elif g.state == BETTING and g.human_turn:
            app.key(ord(dice.choice("cccb")))
        run_for(app, 3, 0.1)
        app.draw()
    assert app.game.hand_number > 3


def test_the_drills(app):
    for line in App.PAGES["Practice"]:
        app.start_play(line, 2)
        while app.game.state != OVER:
            app.key(pygame.K_0 + app.game.answer)
        assert app.game.right == app.game.ROUNDS
