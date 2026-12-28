#!/usr/bin/env python3
# *******************************************************************************************
# *******************************************************************************************
#
#       Name :      machine.py
#       Purpose :   What belongs to the BBC in control.py.
#       Date :      27th December 2026
#       Author :    Paul Robson (paul@robsons.org.uk) and claude.ai
#
# *******************************************************************************************
# *******************************************************************************************
#
#       control.py is the same in every emulator. The settings, and what they do, are at its start.
#
# *******************************************************************************************
# *******************************************************************************************

from control import *

NAME = "the BBC"
GREETING = "BBCCONTROL"
ROMS = "acorn-bbc-micro"
HAS = "turbo sound network profile regs load type joy"
FRAME_RATE = 2000000 / (312 * 128)   # 50.08 frames a second
REGISTERS = ["A","X","Y","S","P","PC"]
FLAGS = ("P","NV-BDIZC")
JOYSTICK = { "up":1,"down":2,"left":4,"right":8,"fire":16 }
PLAYERS = { "1":"1","2":"2" }
DRIVES = { "0":"0","1":"1","tape":"2" }

ALIASES.update({ "break":"resetkey" }) # Old words for them

MODELS = [ "master","b","b+" ]                                                  # bbc_machine.h's order

@Command("reset [master | b | b+] [disk | tape]","turn it off and on, perhaps as another, perhaps holding SHIFT to start the disk",words = (0,2))
def ResetCommand(link,storage,words,args):
    model = [ MODELS.index(w.lower()) for w in words if w.lower() in MODELS ]
    if any(w.lower() not in MODELS + [ "disk","tape" ] for w in words): raise ControlError("usage : reset [master | b | b+] [disk | tape]")
    link.Command("RESET","1" if "disk" in words else "2" if "tape" in words else "0",*[ str(m) for m in model ])

@Command("resetkey","press BREAK","input")
def ResetkeyCommand(link,storage,words,args):
    link.Command("BREAK")

@Command("chips","the 6845's registers, and some of the others","memory")
def ChipsCommand(link,storage,words,args):
    d = bytes.fromhex(link.Command("CHIPS"))
    print("6845  ",d[:18].hex(" ").upper())
    print("ROMSEL {0:02X}, ACCCON {1:02X}, latch {2:02X}".format(*d[18:21]))
    print("1770   status {0:02X}, command {1:02X}, track {2:02X}, sector {3:02X}".format(*d[21:25]))
