# LED Poker

Entex's Electronic Poker of 1979, made again for blind and sighted players.
You can play it entirely by ear. Sighted players get the pocket game with its
blue-green cards. Both play the same game by the same rules.

The extended games are five-card draw, seven-card stud and Texas hold'em with
one to three computer players. The bets are tokens. No real money is ever
involved.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-poker/releases/latest) and run it. You
do not need Python or an administrator password. The installer is not signed,
so Windows may warn about it. If there is no release yet, run it from the
source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays Entex's Electronic Poker of 1979: five-card draw against the
machine, which is the dealer. Press D to deal. You see your five cards. The
dealer's stay face down.

Your cards have the numbers 5, 4, 3, 2, 1 from left to right, as on the
machine. Press the numbers of the cards that you do not want, then Enter,
which is the key GO. Press only Enter to keep all.

Then come up to three bets. Press B, type a bet from 1 to 9999 and press
Enter. The first bet also puts in an ante of 1. After your first bet two cards
of the dealer open, and after the second bet one more. After the third, the
better hand wins.

The dealer may fold, match your bet, or double it. If he doubles, you must
match him: press B, then Enter. If you bet less, you lose, even with the
better hand. He may be bluffing!

A is the key CALL. It ends the hand: the cards are compared for what is in the
pot. If you owe the dealer a match, it is a fold. Before the first bet it
costs nothing.

If two hands are equal, the suits decide: spades, hearts, diamonds, clubs,
from the highest to the lowest. T tells what you have won or lost. Over
100,000 the machine goes back to zero.

| Key | What it does |
|---|---|
| D | Deal |
| 1 to 5 | Choose a card to change, or keep it after all |
| Enter | Go. It ends a draw or a bet. |
| B | Bet, then type a number |
| 0 to 9 | The bet |
| Delete | Clear entry |
| A | Call: end the hand |
| X | All clear: back to zero |
| T | Total: what you have won or lost |
| C | Your cards |
| V | What your hand is worth |
| U | The dealer's open cards |
| S | The bets |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original game

Options:

- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it acts.

### The extended games

- **Five-card draw:** everyone may change cards once
- **Seven-card stud:** four of your seven cards are open
- **Texas hold'em:** two cards of your own and five for all

Options:

- **Opponents:** 1; 2; 3. At first 1. How many computer players sit at the
  table.
- **Computer players:** easy; regular; hard. At first regular. How well they
  play.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits before it acts.
- **Practice:** Which hand wins; Name the hand.

## How to play the extended games

### Five-card draw

Everyone puts in 1 token and gets five cards. There is a round of betting,
starting left of the button. Then each player may change any number of cards
once. After a second round of betting the best hand wins.

Space marks a card that you want to change, and D changes them. To keep all
five, mark none and press D.

Bets have fixed sizes: 2 tokens, and 4 in the later rounds. After a bet there
can be three raises. Everyone starts with 100 tokens. If you cannot pay a call
in full, you call with what you have and play for that part of the pot.

From high to low: straight flush, four of a kind, full house, flush, straight,
three of a kind, two pairs, pair, high card. If two are the same, the higher
cards win. Suits never count, so a pot can be shared.

| Key | What it does |
|---|---|
| C | Check or call |
| B | Bet or raise |
| F | Fold |
| Left and Right Arrow | Go through your cards |
| H | Your cards |
| V | What your hand is worth now |
| T | The table: open cards, and who is still in |
| S | Tokens and the pot |
| L | What you can do now |
| Enter | The next hand |
| Space | Mark a card to change it |
| D | Change the marked cards |

### Seven-card stud

Everyone puts in 1 token and gets two cards face down and one face up. Then
three more cards come face up, and a last one face down. There is betting
after each. The best five of your seven cards count.

The lowest open card must bring in 1 token. If two are equal, the suit
decides, from the lowest: clubs, diamonds, hearts, spades. The others call it,
or raise to 2. From then on the best open cards speak first. From fifth street
on, bets are 4.

Bets have fixed sizes: 2 tokens, and 4 in the later rounds. After a bet there
can be three raises. Everyone starts with 100 tokens. If you cannot pay a call
in full, you call with what you have and play for that part of the pot.

T tells the open cards of all players. They tell you what others may have, and
which cards you can no longer get.

| Key | What it does |
|---|---|
| C | Check or call |
| B | Bet or raise |
| F | Fold |
| Left and Right Arrow | Go through your cards |
| H | Your cards |
| V | What your hand is worth now |
| T | The table: open cards, and who is still in |
| S | Tokens and the pot |
| L | What you can do now |
| Enter | The next hand |

### Texas hold'em

Everyone gets two cards. Five cards come open on the table for all: three at
once, the flop, then the turn, then the river. The best five of your two and
those five count.

Left of the button the first player puts in a small blind of 1, and the next a
big blind of 2. With two players, the button has the small blind. There is
betting before the flop and after each step. From the turn on, bets are 4.

Bets have fixed sizes: 2 tokens, and 4 in the later rounds. After a bet there
can be three raises. Everyone starts with 100 tokens. If you cannot pay a call
in full, you call with what you have and play for that part of the pot.

The keys are the same as above.

### Hand ranking drills

Which hand wins: you hear two hands of the same kind and press 1 or 2, or 3 if
they are equal. Then you hear what they are worth.

Name the hand: you hear five cards and press a number. 1 high card, 2 a pair,
3 two pairs, 4 three of a kind, 5 a straight, 6 a flush, 7 a full house, 8
four of a kind, 9 a straight flush.

| Key | What it does |
|---|---|
| Number keys | Your answer |
| C | The cards again |

## Practice

Practice is in Options, when Game type is extended.

- **Which hand wins:** ten pairs of hands to compare
- **Name the hand:** ten hands to name

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original poker

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Choose a card to change, or keep it after all. The bet. |
| A | Type the character that you chose. If you chose none: Go. It ends a draw or a bet. |
| Right trigger | Go. It ends a draw or a bet. |
| B | Call: end the hand. |
| X | Your cards. |
| Y | What your hand is worth. |
| Left bumper | Deal. |
| Right bumper | Bet, then type a number. |
| Left trigger | The dealer's open cards. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Clear entry; All clear: back to zero; Total: what you have won or lost; The bets. |

### Five-card draw

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| A | The next hand. |
| B | Fold. |
| X | Mark a card to change it. |
| Y | Change the marked cards. |
| Left bumper | Check or call. |
| Right bumper | Bet or raise. |
| Left trigger | Your cards. |
| Right trigger | What your hand is worth now. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The table: open cards, and who is still in; Tokens and the pot; What you can do now. |

### Seven-card stud, Texas hold'em

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through your cards. |
| A | The next hand. |
| B | Fold. |
| X | Your cards. |
| Y | What you can do now. |
| Left bumper | Check or call. |
| Right bumper | Bet or raise. |
| Left trigger | The table: open cards, and who is still in. |
| Right trigger | What your hand is worth now. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Tokens and the pot. |

### Hand ranking drills

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Your answer. |
| A | Type the character that you chose. If you chose none: Go on after the last hand. |
| X | The cards again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Poker`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDPokerSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `hands.py`: what poker hands are worth, and their names
- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: its keys, words and sounds
- `game.py`: draw, stud and hold'em: betting, pots and the computer's players
- `tables.py`: their keys, words and sounds, and the drills
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `cardplay.py`: a hand to walk through, shared by the card games
- `vfd.py`: the look of the pocket card games
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Poker is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Entex, and contains no part
of its programs, manuals, recordings or artwork.
