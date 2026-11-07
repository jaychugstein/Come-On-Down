# Come On Down

![Come On Down](images/banner.png)

A feel-good game-show chain of bonus games where you can't lose: every game feeds the next.
Pull the slot machine for dice, throw the dice for coins, drop the coins down the Plunko board
for cash and prizes, spin the grand wheel, open a mystery box, then decide whether to risk it
all on a coin flip.

By **jaychugstein** · MIT License · Arduboy FX / FX-C (uses the FX flash chip).

**Play it in your browser:** https://jaychugstein.github.io/Come-On-Down/ (works on phones too)

<table>
<tr><td><img src="images/screenshot1.png" width="384"></td><td><img src="images/screenshot2.png" width="384"></td></tr>
<tr><td><img src="images/screenshot3.png" width="384"></td><td><img src="images/screenshot4.png" width="384"></td></tr>
<tr><td><img src="images/screenshot5.png" width="384"></td><td><img src="images/screenshot6.png" width="384"></td></tr>
</table>

## Controls

| Button | What it does |
|---|---|
| A or B | Pull the lever, stop a reel, throw a die, drop a coin, open, pick, next screen |
| Left / Right | Pick a Plunko lane · pick a mystery box · pick heads or tails, yes or no |
| A or B (hold) | Wind up the grand wheel; let go to spin it (or just tap) |
| Up / Down | Sound on or off (sound screen) |
| Left / Right or A | Back to the title / play again (score screen) |

A and B do the same thing.

## The games

1. **Dice-O-Matic slot machine:** each reel lands on 1, 2 or 3 dice. Match all three for
   3 bonus dice. Every die is worth $1,000.
2. **Dice:** each press throws one die onto the table (tap fast to throw them all). Their
   total is your coins, plus $100 a pip.
3. **Plunko:** drop your coins one at a time. The pucks bump each other on the way down.
   Slots pay cash, every gem slot puts a prize on the grand wheel (8 prizes and the last one
   is the Dream House), and the ? slots win a mystery box (one per game).
4. **Grand wheel:** watch your prizes go on, then hold to wind it up and let go:
   cash, a prize, Spin Again, Double Cash or a Mystery Box.
5. **Mystery box:** if you won one, pick one of three boxes.
6. **Double or nothing:** flip a coin for your cash. Call it right and it doubles; call it
   wrong and it's gone. Your prizes are always safe.

Your cash plus what your prizes are worth is your score. Your best score is saved on the FX chip.

## Installing

The ready-made files are in [`release/`](release/):

- `ComeOnDown.arduboy`: the package for the Arduboy FX cart builders and tools
  (includes the game, its FX data, its 4 KB save block and the cart image).
- `ComeOnDown.hex`, `ComeOnDown-fxdata.bin`, `ComeOnDown-fxsave.bin`, `title.png`:
  the same files on their own.

## Building it yourself

- **Arduino IDE:** open `ComeOnDown/ComeOnDown.ino` with the Arduboy2, ArduboyTones
  and ArduboyFX libraries installed, and upload. Then write
  `ComeOnDown/fxdata/fxdata.bin` to the FX chip (for example with the Arduboy FX
  upload tools) for development.
- **Command line:** `build.sh` builds `build/ComeOnDown.hex` with avr-gcc
  (set the library paths at the top).
- **Art and text:** the font, text, prize names and pictures, and the title screen are made by
  the Python scripts in `art/`. Run `fxpack.py`, which writes `fxdata.h` and the FX data.

The web player in `docs/` uses [Ardens](https://github.com/tiberiusbrown/arduboy_emulator)
by tiberiusbrown (see `docs/ARDENS_LICENSE.txt`).
