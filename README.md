# Deathsmiles IIX (Xbox 360) – 4:3 fill zoom

**DISCLAIMER: This is meant only if you desire to play Deathsmiles 2 Arcade on a 4:3 display at 480i. If you're playing the game on an HD display, over HDMI signal, at 720/1080p, you don't need this patch.**

Many of Cave's Xbox 360 releases use what's called a "Wide Mode" developed for 4:3 aspect ratio screens, in case someone wants to play the original arcade mode on a CRT, at 480i.
It's clear that Deathsmiles 2's arcade mode was slapped in at the last minute, so it lacks many features like replay viewing, the initials entry screen, a training mode, and, last but not least, a Wide Mode.
This patch corrects that. It makes the 16:9 picture fill a 4:3 screen. On a 4:3 display (480p/480i "Normal" setting, or a CRT), the stock game draws its 16:9 picture letterboxed inside the 4:3 frame.

The patch is for **RGH/JTAG/softmod consoles** running the game from extracted files (a `default.xex` and a `module` folder). Only you can make the patched files, from your own copy of the game: this repository contains no game data.

## What changes in game

| Before (stock 360 on 4:3) | After the patch (hold the BACK button at boot) |
|---|---|
| 16:9 picture letterboxed inside the 4:3 frame | Picture zoomed 4/3 to fill the 4:3 screen |
| Black bars at top and bottom | No black bars; 1/8 of the picture is cut off the left and right sides |
| — | Boot without holding the BACK button for the normal letterboxed picture |

Screenshots from a real console (RGH, 480p 4:3), stock picture on the left, BACK held at boot on the right:

| | Stock (letterboxed) | Patched (4:3 fill) |
|---|---|---|
| Title screen | <img src="screens/title_off.png" width="400"> | <img src="screens/title_on.png" width="400"> |
| Deathsmiles IIX / Arrange mode | <img src="screens/iix_off.png" width="400"> | <img src="screens/iix_on.png" width="400"> |
| Arcade mode (4:3 game) | <img src="screens/arcade_off_full.png" width="400"> | <img src="screens/arcade_on.png" width="400"> |

In the IIX and Arrange modes, the left and right edges of the 16:9 playfield are cut off. Arcade mode is a 4:3 game drawn inside the 16:9 frame, so on a 4:3 screen it is small with black bars on all sides. With the zoom it fills the screen. The game's own screen settings in Arcade mode can adjust the picture further.

Hold the **BACK button** on any controller while the game boots, and keep holding it until the title screen. The picture fills the 4:3 screen. Boot without holding it for the normal letterboxed picture. The choice holds until the next boot.

Known issue: the Xbox Guide is zoomed too while the zoom is on. The Guide is drawn into the same frame, but still looks okay.

Tested on real hardware (RGH, PAL console, 480p 4:3 over HDMI and 480i over SCART cable). The patcher output is byte-identical to the tested build.

## How it works

The game's statically linked D3D scaler-parameter function (title update address `0x82191E40`, 2 callers) gets wrapped by a small PowerPC cave at `0x825386C0`. When BACK was held at boot, the cave crops the scaler's source rectangle by 1/8 on every side. The cave checks pads 1-4 through the game's `XInputGetState`. The game itself draws nothing different.

Title update 1.0.1.0 is built in. The patcher applies the title update to `default.xex` and the 4 module DLLs, so the title update must be disabled on the console afterwards.

## How to patch

You need **Python 3.8+** and **pycryptodome**:

```
pip install pycryptodome
```

You also need the title update file `TU_11LK1UP_0000004000000.0000000000081` (version 1.0.1.0). You can copy it from your console's `Content\0000000000000000\435A07D9\000B0000\` folder, or use your own backup.

1. Copy the game's files to your PC (the folder with `default.xex` and `module`).
2. Put the TU file in the game folder, or next to the patcher, or pass its path as the second argument.
3. Drag the game folder onto `ds2_wide.bat`, or run
   `python ds2_wide.py "path\to\game folder" "path\to\TU_11LK1UP_0000004000000.0000000000081"`.
4. Copy the patched `default.xex` and `module` folder back to the console (replace the old ones).
5. Disable the Deathsmiles IIX title update in Aurora/FSD, because it is now built in.

The patcher:

- checks the TU file and all 5 game files (`default.xex` + 4 module DLLs) before writing anything. If any file is not the copy it expects, it changes **nothing** and tells you which file;
- keeps a backup of every original next to it (`*.bak`), and does not overwrite an existing backup;
- writes the patched `.xex` files unencrypted and uncompressed (larger files, normal for RGH/JTAG);
- can safely be run again (it says "already patched").

**To undo:** rename the `.bak` files back over the patched files, and re-enable the title update.

## Files

| File | Purpose |
|---|---|
| `ds2_wide.py` | the patcher |
| `ds2_wide.bat` | drag-and-drop launcher for Windows |
| `ds2_wide.json` | patch data: TU hash, per-file hashes, and image patch runs |
| `stfs.py`, `lzx.py`, `xexcommon.py`, `xexpatch.py`, `xexbuild.py`, `xexverify.py` | STFS, LZX, and XEX2 format support |

## Credits

- XEX2, STFS, and LZX format details from the [xenia](https://github.com/xenia-project/xenia) project (ported, not run). The rebuilt `.xex` layout follows xsdk's `elf2xex`.
- Deathsmiles IIX © CAVE. This is an unofficial fan patch, not affiliated with CAVE or Microsoft.

## License

MIT for the code in this repository (see `LICENSE`). No game files are included or distributed.
