# Come On Down

![Come On Down](images/banner.png)

A feel-good game-show chain of bonus games where you can't lose: every game feeds the next.
Pull the slot machine for dice, throw the dice for coins, drop the coins down the Plunko board
for cash and prizes, spin the grand wheel, open a mystery box, then decide whether to risk it
all on a coin flip.

By **Jay Chugstein** (jaychugstein) · MIT License · Arduboy FX / FX-C (uses the FX flash chip).

## Get it

- **In your browser:** [play it now](https://jaychugstein.github.io/Come-On-Down/) (works on phones too)
- **On your Arduboy, the easy way:** [open this page and click once](https://jaychugstein.github.io/Arduboy-Collection/). It puts all 15 of my games on an FX or FX-C, this one included, and replaces what's on there now
- **Just this game, on an Arduboy FX-C** (USB-C socket): [download ComeOnDown-FX-C.arduboy](https://github.com/jaychugstein/Come-On-Down/raw/main/release/ComeOnDown-FX-C.arduboy)
- **Just this game, on an Arduboy FX** (micro USB socket): get ComeOnDown.arduboy from [Releases](https://github.com/jaychugstein/Come-On-Down/releases/latest)
- To put a download on, open the [Arduboy Web Flasher](https://bateske.github.io/ArduboyWebFlasher/) in Chrome or Edge and pick the file
- **On your POOM:** [install it from this page](https://jaychugstein.github.io/POOM-Apps/#arduboy)
- **All 15 of my games together:** [The Jay Chugstein Collection](https://github.com/jaychugstein/Arduboy-Collection)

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

- `ComeOnDown.arduboy` (FX) and `ComeOnDown-FX-C.arduboy` (FX-C): the package for the Arduboy FX cart builders and tools
  (includes the game, its FX data, its 4 KB save block and the cart image).
- `ComeOnDown.hex`, `ComeOnDown-fxdata.bin`, `ComeOnDown-fxsave.bin`, `title.png`:
  the FX files on their own.

## Building it yourself

- **Arduino IDE:** open `ComeOnDown/ComeOnDown.ino` with the Arduboy2, ArduboyTones
  and ArduboyFX libraries installed, and upload. Then write
  `ComeOnDown/fxdata/fxdata.bin` to the FX chip (for example with the Arduboy FX
  upload tools) for development.
- **Command line:** `build.sh` builds `build/ComeOnDown.hex` with avr-gcc
  (set the library paths at the top).
- **Art and text:** the font, text, prize names and pictures, and the title screen are made by
  the Python scripts in `art/`. Run `fxpack.py`, which writes `fxdata.h` and the FX data.

The web player in `docs/` runs the real game file in the Ardens emulator.

## Credits

Made by Jay Chugstein (jaychugstein). I didn't make the parts below. These people did, and I'm grateful to every one of them.

| What | Who | Licence |
| --- | --- | --- |
| [Arduboy2](https://github.com/MLXXXp/Arduboy2) | Scott Allen, from the [Arduboy library](https://github.com/Arduboy/Arduboy) by Kevin Bates and others | BSD-3-Clause |
| [ArduboyFX](https://github.com/MrBlinky/ArduboyFX) | Mr.Blinky | CC0 |
| [ArduboyTones](https://github.com/MLXXXp/ArduboyTones) | Scott Allen | MIT |
| [Arduino AVR core](https://github.com/arduino/ArduinoCore-avr) | Arduino and its contributors | LGPL-2.1 |
| [Ardens](https://github.com/tiberiusbrown/Ardens), the emulator that runs the browser version | Peter Brown | [MIT](docs/ARDENS_LICENSE.txt) |
| [Poppins](https://github.com/itfoundry/Poppins) lettering | Indian Type Foundry | SIL Open Font License |

The [Arduboy](https://www.arduboy.com) was created by Kevin Bates. This is a fan-made game. It isn't made, approved or supported by Arduboy.

## License

MIT. See [LICENSE](LICENSE).
