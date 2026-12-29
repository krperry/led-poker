"""The original Poker, checked against its manual."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from cards import cards
from classic import (BET, DONE, DRAW, IDLE, WAIT, Dealer, keep_which)
from gamemenu import THE_ORIGINAL
from hands import with_suits


def dealt(you="AS AH AD 3C 9H", his="2C 5D 7H 9S JC", seed=1):
    game = Dealer(seed)
    game.deal()
    game.you, game.his = cards(you), cards(his)
    game.deck = [c for c in game.deck if c not in (*game.you, *game.his)]
    return game


def settle(game):
    while game.moving:
        game.update(0.1)


def bet(game, amount=0, answer=None):
    """answer: what the dealer does, put in place of his thinking."""
    game.bet_key()
    for digit in str(amount or ""):
        game.digit(int(digit))
    if answer:
        class Fixed:
            def random(self):
                return {"match": 0.9, "double": 0.99, "fold": 0.0}[answer]
        game.dice = Fixed()
    game.go()
    settle(game)


def test_places_and_drawing():
    game = dealt()
    game.digit(5)                        # the first card from the left
    game.digit(1)
    game.digit(1)                        # after all, keep it
    game.go()
    assert game.you[1:] == cards("AH AD 3C 9H") and game.you[0].rank != 14
    settle(game)
    assert game.state == WAIT and len(set(game.you + game.his)) == 10


def test_the_dealers_cards_open_after_the_bets():
    game = dealt()
    game.go()
    settle(game)
    seen = [game.open_cards]
    game.his = cards("KC KD KH KS 2C")
    for _ in range(3):
        bet(game, 10, "match")
        seen.append(game.open_cards)
    assert seen == [0, 2, 3, 5] and game.state == DONE
    assert game.mine == game.theirs == 31 and game.won == -31


def test_an_ante_of_1_is_automatic():
    game = dealt()
    game.go()
    settle(game)
    game.bet_key()
    assert game.mine == game.theirs == 1


def test_a_doubled_bet_must_be_matched():
    for pay, won in ((0, True), (4, False)):
        game = dealt()
        game.go()
        settle(game)
        game.his = cards("2C 5D 7H 9S JC")
        bet(game, 10, "double")
        assert game.owed == 10 and game.theirs == 21
        bet(game, pay, "match")          # nothing typed: GO matches
        bet(game, 10, "match")
        assert game.state == DONE
        assert (game.winner == "player") == won
        assert game.won == (31 if won else -25)


def test_call_compares_or_folds():
    game = dealt()
    game.go()
    settle(game)
    game.call()
    assert game.won == 0 and game.state == DONE
    for answer, won in (("match", 11), ("double", -11)):
        game = dealt()
        game.go()
        settle(game)
        game.his = cards("2C 5D 7H 9S JC")
        bet(game, 10, answer)
        game.call()
        assert game.won == won


def test_the_dealer_folds_without_showing():
    game = dealt()
    game.go()
    settle(game)
    game.his = cards("2C 3D 4H 9S 7C")
    bet(game, 500, "fold")
    assert game.winner == "player" and game.won == 1
    assert game.folded and game.open_cards == 0


def test_suits_decide_equal_hands():
    assert with_suits(cards("KS KC 9D 5C 3H")) > with_suits(
        cards("KH KD 9S 5S 3S"))


def test_the_total_cannot_pass_100000():
    game = dealt()
    game.won, game.mine, game.theirs = 99_990, 50, 50
    game.finish("player")
    assert game.won == 0


@pytest.mark.parametrize("hand, kept", (
    ("AS AH 3D 4C 9H", 2), ("2S 5S 9S KS KD", 2), ("2S 5S 9S KS 3D", 4),
    ("5S 6D 7H 8C KD", 4), ("AS KD 4H 7C 2D", 2), ("2S 3D 4H 5C 6D", 5)))
def test_what_the_dealer_keeps(hand, kept):
    assert len(keep_which(cards(hand))) == kept


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play(THE_ORIGINAL, 3)
    return app


def test_a_hand_through_the_keys(app):
    assert app.game.state == IDLE
    app.key(pygame.K_d)
    run_for(app, 1)
    assert app.game.state == DRAW and "5, " in app.spoken[-1]
    app.key(pygame.K_1)
    assert "change" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_RETURN)
    run_for(app, 2)
    hidden = [c.name for c in app.game.his]
    for number in range(3):
        if app.game.state == DONE:
            break
        app.key(pygame.K_b)
        assert app.game.state == BET
        if not app.game.owed:
            app.key(pygame.K_5)
        app.draw()
        app.key(pygame.K_u)
        shown = app.game.open_cards
        told = " ".join(app.spoken)
        assert not [c for c in hidden[shown:] if c in told
                    and c not in [x.name for x in app.game.you]]
        app.key(pygame.K_RETURN)
        run_for(app, 2)
    assert app.game.state == DONE and heard(app, "bet")
    run_for(app, 1)
    assert "Press D to deal" in app.spoken[-1]
