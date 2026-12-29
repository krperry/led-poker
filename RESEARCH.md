# Research

The game that Play starts is Entex's Electronic Poker of 1979. This says what
is known about it, how it was found, and what is a guess.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Entex-Poker)
- [Centre for Computing
  History](https://www.computinghistory.org.uk/det/70171/Electronic-Poker/)
- Pagat on [poker betting](https://www.pagat.com/poker/rules/betting.html),
  [hand ranking](https://www.pagat.com/poker/rules/ranking.html), [five-card
  draw](https://www.pagat.com/poker/variants/5draw.html), [seven-card
  stud](https://www.pagat.com/poker/variants/7stud.html) and [Texas
  hold'em](https://www.pagat.com/poker/variants/texasholdem.html), for the
  extended games

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Display | a wide blue-green display; the dealer's five cards on the left, yours on the right with the numbers 5 to 1 | manual |
| Draw | choose the numbers and press GO; the dealer's cards flicker while he draws | manual |
| Bets | an ante of 1, then up to three bets of 1 to 9999 | manual |
| Dealer | folds, matches or doubles; he can bluff, and does not know your cards | manual |
| His cards | two open after the first bet, a third after the second, all after the last | manual |
| A doubled bet | must be matched, or you lose even with the better hand; BT and GO match it | manual |
| Call | ends the hand | manual |
| Suits | spades, hearts, diamonds, clubs, for equal hands | manual |
| Limit | a total over 100,000 shows zero | manual |

## Guesses and choices

- When the dealer folds, matches or doubles, and which cards he changes. The
  manual does not say.
- That he does not double on the third bet, as it ends the hand
- That GO without a number repeats your last bet, or bets 1
- That a call without a debt compares the cards for what is in the pot
- All sounds

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The keys C, V, U and S, and the high score
- The words that name a hand

## The rules of the extended games

They follow the usual rules on Pagat, with these choices: everyone has 100
tokens, antes are 1, blinds 1 and 2, bets 2 and then 4, with one bet and three
raises in a round. You may change all five cards. A player who cannot pay a
full bet or raise can only call, with what is left. An uncalled part goes
back, and a token that cannot be shared goes to the first winner left of the
button.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
