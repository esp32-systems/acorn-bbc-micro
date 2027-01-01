# Changes, newest first

## 1st January 2027 : version 1.6

- **Ctrl-F11 opens the menu**, and closes it. It was Print Screen, which Windows and Linux use for a picture of the screen. Print Screen is now an ordinary key.
- **The Windows and Linux downloads have `control.py`**, which works the emulator from a script or the command line. It needs Python 3. `control.md` has its commands.
- `install.md` explains the launcher, which keeps several emulators on the board.

## 1st January 2027 : version 1.5

- **On the SD card, everything but the ROMs is in `/software/acorn-bbc-micro`**, which was `/acorn-bbc-micro`. Move yours, or it won't find them. That is the games, the disks, and the settings. The ROMs stay in `/systems/roms/acorn-bbc-micro`.
- **The 65C02's decimal `SBC` is right for bytes that aren't decimal** (with a digit from A to F) as well : `$00 - $0F` is `$8B`, not `$9B`. No program is known to need it. Found by the published tests of each opcode, in the Foenix F256's emulator.
- **The function keys are the computer's own again** : of those that controlled the emulator only Ctrl-F12 (turbo) is left, and the rest is in the menu (Print Screen).
- **On the PC, a file is started by its name by itself**, as the last thing on the line. `-start` is for one on the storage. `usage.md` has them.
- The parts that the emulators have in common are in one place, https://github.com/esp32-systems/components, as `source/shared`. Nothing is different to use. A `git clone` needs `--recurse-submodules`, or the first `make` fetches it.

## 29th December 2026 : version 1.4

- **On the SD card, the ROMs go in `/systems/roms/acorn-bbc-micro`**, which were in `/roms`. **Everything else is in `/acorn-bbc-micro`**, which was `/bbc`. Move yours, or it won't find them.
- **A quick tap of Scroll Lock always stops it for the debugger**, and quick taps of the debugger's own keys work too. One that was let go before the debugger looked was missed.
- **The menu's lists start in `/acorn-bbc-micro`**, if it is there and nothing has been chosen yet, and not at the top of the card.
- **The lists of files show everything.** What can't be used here is grey, after the rest.

## 28th December 2026 : version 1.3

- **Shift-Pause goes to the launcher's menu**, and so does Ctrl-Alt-AltGr with Shift, on a board that has the launcher.
- **`control.py` is the same in every one of these emulators.** What is only for this one is in `machine.py`, beside it. All the commands are in `documents/control.md`. Some have changed : `run` takes its frames in decimal. It can `try` a file from the PC, and `shot` takes PNG or PPM.
- **The debugger's keys are the same in every one of these emulators.** Up and Down move its memory, and Escape runs it. They are all in `documents/usage.md`.

## 26th December 2026 : version 1.2

- **43 games** were each played for 20 minutes, at random. None crashed.
- **The board's green LED flashes while something loads.**
- **The VIA's timer 1 doesn't go off again after a one shot** if free running is turned on later, until the timer is written. The Oric's ROM showed it.
- **Tapes load about three times quicker** than they did : each byte comes soon after the last is taken. 89 tapes load the same as at the real speed.
- **In a list of files, a letter goes to the first name that starts with it**, and again to the next.

## 26th December 2026

- **Version 1.1.**
- Tapes : `.uef`, loading and saving.
- Empty disks and tapes can be made from the menu.
- The debugger, on Scroll Lock, for both processors.
- Turbo : the CPU alone made faster.
- The Model B and B+ have RAM in sockets 4 to 7.
- **It is quicker on the board.** Only the lines that have changed are queued. At BASIC's prompt the Master takes 63% of core 0, not 79%.

## 25th December 2026

- **Version 1.0.**
- **The monitor is always 60Hz.** "Display" isn't in the menu any more (the owner). The machine itself is still 50Hz.
- A ROM that is copied to the card later is found when its model is chosen, without restarting the board.
- **It is quicker on the board.** Citadel and Repton 2 ran at half speed at their titles, and now have 40% and 65% to spare. While an interrupt was on, the CPU was run one instruction at a time. What each byte looks like is now kept, instead of worked out each time. 93 games give the same pictures and memory as before, on both models.
- **The board's screen no longer stays blank when it starts.** A frame cut short, as the BBC sets up its screen, left lines that the drawing task was never woken for, and nothing was drawn after that.
- **It runs on the board**, at full speed. Castle Quest was the first game there.
- Settings are saved on a new SD card : `/bbc` is made if it isn't there. The Master's battery memory isn't saved before there is any.
- Tests for the 6845 and the disk controller, and the rest of the documents.
- A Model B and a B+, joysticks, and the Master's clock. Only the chosen model's ROMs have to be there.
- The menu, settings and `control.py`.
- Sound.
- Disks, for DFS and ADFS.
- The first version : a Master that runs BASIC, in every screen mode.
