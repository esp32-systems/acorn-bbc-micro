# Using it

It is a BBC Master 128, a Model B or a Model B+. It needs ROMs : see `roms.md`.

## On a PC

```
make -C source/bbc emulator
build/bbc -load game.ssd
build/bbc -model b -load game.ssd
```

It needs a C compiler, CMake and SDL3. `build/bbc --help` lists the options.

| | |
| --- | --- |
| `<file>` | Start this file, from anywhere on the PC. It can be before or after the options |
| `-start <file>` | Start one that is on the storage |
| `-model <name>` | `master` (as it is without this), `b`, `b+` |
| `-load <file>` | A disk or tape from the PC, and start it. SHIFT is held for a disk, so it starts itself |
| `-a` `-b` `<path>` | A disk on the storage, in drive 0 or 1 |
| `-tape <path>` | A tape on the storage |
| `-turbo` | The CPU as fast as it will go |
| `-debug` | Start in the debugger |
| `-speed <n>` | Times real speed, 1 to 16. 0 is flat out |
| `-type <text>` | Type it when it has started. `\n` is RETURN |
| `-frames <n>` `-screenshot <file>` `-dump <file>` `-samples <file>` | Run for so long, then save the picture, the memory, or the sound |
| `-storage <dir>` `-headless` `-control [port]` | Where the "SD card" is, no window, and `control.py` |

## Keys

Letters, digits and most signs are as they are on the PC's keys. The others :

| | |
| --- | --- |
| F1 to F9, F10 | f1 to f9, f0 |
| Escape | ESCAPE |
| F12, Pause | BREAK. CTRL-BREAK is Ctrl-Pause, as Ctrl-F12 is turbo |
| End | COPY |
| Backspace, Delete | DELETE |
| Ctrl-F11 | The menu |
| Scroll Lock | The debugger |
| Ctrl-F12 | The CPU's turbo, on or off |
| Ctrl-Escape | Restart, as if it was turned off and on |

Gamepads are the joysticks. Any of the four buttons fires.

## Disks

If a disk doesn't start itself, type `*CAT` to see what is on it, then `CHAIN "name"` for a BASIC program, or `*RUN name` for the others. On the Master, `*ADFS` and `*DISC` change between the two kinds.

| | |
| --- | --- |
| `.ssd` `.dsd` | DFS disks, of one side or two |
| `.adf` `.adl` | ADFS disks, the same. Only the Master has the ROM for these |

What is written to a disk is saved a second after the last of it.

**Many games were written for the Model B, and don't work on a real Master either.** Try that if one doesn't start.

"(make an empty one here)", in the list of disks, makes a DFS disk of 200K.

## Tapes

Choose a `.uef` file for "Tape", then "Restart, and start the tape". It types `*TAPE`, and then `CHAIN""` for a BASIC program or `*RUN` for the others. A Model B or B+ is started without its disk ROM, as many programs on tape need the memory that it uses.

The BBC starts and stops the tape itself. While it turns, everything runs as fast as it can, unless "Tapes load" is "Normal".

To save, type `*TAPE` and then `SAVE"name"`, and RETURN when it asks. It goes at the end of the tape, and the file is saved a second later. "Rewind the tape" goes back to the start of it, to load what was saved. The list has "(make an empty one here)" too.

## Turbo, and more memory

"CPU" in the menu can be "Turbo" : the processor runs as fast as it will go, but the picture, sound and clocks don't. BASIC is quicker. Things that count instructions to wait are too quick.

A Model B or B+ has 64K of RAM in sockets 4 to 7, as the Master does, for the games that use it. "B and B+ spare sockets" takes it out.

## The debugger

Scroll Lock stops the BBC, and shows the processor, its program, and memory. F7 runs one instruction, F8 runs a whole subroutine, and F9 stops at the instruction at the top. F5 goes on. F3 shows the RAM, 16K at a time, with F4 and F6. A typed number is the program's address, or the memory's with SHIFT. Up and Down move the memory, a screenful at a time. Escape runs too, F1 restarts, and F2 goes back to where it is. Tab shows the picture while it is held.

## The menu

It chooses the model, the disks, the tape, the speed and the volume. The model changes at the next restart. What you choose is kept in `bbc.cfg`, which on the board is in `/software/acorn-bbc-micro` on the SD card. So is whatever `*CONFIGURE` changes on the Master, which a real one keeps with a battery.

## Controlling it from the PC

`source/scripts/control.py` controls the emulator from a PC while it runs : the board, over its USB-C cable, or with `-r` the PC version, if that was started with `-control`. In the Windows and Linux downloads it is beside the emulator, as `control.py`, and needs Python 3. It copies files, starts programs, presses keys, takes pictures, reads and changes memory, and measures the speed. [control.md](control.md) has all its commands, as `-h` does.

```
control.py shot   save the display, as shot.png
```

## The launcher

On a board with the launcher, which keeps several systems in its flash, **Shift-Pause goes to the launcher's menu**, and so does Ctrl-Alt-AltGr with Shift. The machine is stopped at once, as when the board is reset. Without the launcher it does nothing.
