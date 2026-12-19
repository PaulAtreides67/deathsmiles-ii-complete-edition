# Technical notes

For players, everything you need is in the [README](README.md).

## What is patched

Title update 1.0.1.0 is built in: the patcher applies the title update to `default.xex` and the 4 module DLLs, so the title update must be disabled on the console afterwards. Only `default.xex` and `module/xbox360000.dll` (the Arcade engine) get code changes; the other three modules are the title-updated originals.

The patcher output is byte-identical to the build tested on hardware (2.2 = training test 29).

### Full-screen mode (`default.xex`)

The game's statically linked D3D scaler-parameter function (title update address `0x82191E40`, 2 callers) is wrapped by a small PowerPC cave at `0x825386C0`. When BACK was held at boot, the cave crops the scaler's source rectangle by 1/8 on every side. The cave checks pads 1-4 through the game's `XInputGetState`. The game itself draws nothing different.

### Arcade training (`default.xex` + `xbox360000.dll`)

- The training scene in `default.xex` is shared by all modes (mode 0/1/2, Arcade = 2). Its init (`0x82135AE0`) and item text/edit code get hooks so Arcade has its own 11-row option list (PLAYER TYPE, FIELD, STAGE, BOSS, POWER UP, ITEM, TOTAL ITEM, LIFE STOCK, BOMB STOCK, GAME START, EXIT) and field list (A, B, C, D, H, Final, H-Final). Cave: `0x82598000`.
- The Arcade menu's SCORE ATTACK row is replaced by TRAINING MENU (opens the training scene) and a REPLAY row is added (6 rows).
- In `xbox360000.dll` (cave at `0x881EC000`), play type 5 (training) applies the settings: every stage-order entry is set to the chosen field, each field starts in its normal chapter slot (stage-order vtable slot `0x28` + the stage load hook; H/Final preload the `music2` bank), the stage start (`0x8803E610`) sets item counters, power-up, lives and bombs instead of halving the total, and hides NOW LOADING. Character select is skipped (the select UI's curtain calls are replayed), the run starts without the chapter card (complete mode 2), and a clear ends the run the way X mode's training does.

### Boss start

With BOSS set to Boss, the stage start (hook at `0x880C3868`) runs only the stage's camera path and the enemy check, with no game steps or drawing, until the camera reaches the boss (path distance A 6815, B 10560, C 2787, D 4440). Enemies passed on the way are not created (hook on the create call `0x880369C0`); the boss is kept and created on arrival. Field D's boss is created by the camera path itself. If the boss isn't reached within 15 seconds or 20000 steps, the stage simply goes on from where it got to. H and Final are not supported.

### Arcade replays

Arcade already had a replay object (`pm+0x240C`, buffer `ctx+0x8128`) and shares the save/list UI with X mode (`DSAC` files), but it passed replay length 0 to ctx vfn `0x28` (`li r6,0` at `0x881B5AE4`), never entered the save hand-off state, and never opened replay blocks. The patch passes the length, routes the end of a normal run (state 8) through the hand-off state, restores X mode's two block calls (game task init and between stages, vfn 8), points the REPLAY row at the replay list (ranking scene subtype 3) and plays the chosen file with play type 2.

### Arrange music

- `default.xex`: the Arcade game settings get an ARRANGE MUSIC row. It uses the same settings byte as X mode (`+0x50`, copied to `ctx+0x508290` at run setup) and the same DLC flag (`ctx+0x508240`).
- `xbox360000.dll`: with the setting on and the DLC present, the scene loader (`0x881D52FC`) opens `DSD501/512/513/514.bin` instead of `DSD301/312/313/314.bin`. The character select song is an extra pair of sound bank resources (ids `0x413`/`0x414`) loaded with scene 2, and its start moves behind that load.
- The 4 new packages are built on the PC by `dsdpkg.py` from the player's own files: the Arcade package with its music banks replaced by those of the matching arrange package (`DSD052/053/054/058`); `DSD513` also gets the two select banks from `DSD056`. Sources and results are checked by SHA-1. No original `res` file is changed.

### Auto-fire

The RB/LB auto-fire pattern (RB 3 on/1 off, LB 1 on/3 off) is driven by a per-frame counter (`0x88307CE0`). During slowdown the game logic only reads input every other frame, always on the same phase, so it could see "off" every time. The counter now advances once per logic step.

## Command line

`python ds2_qol.py "path\to\game folder" ["path\to\TU file"]`. Without the second argument, the patcher looks for the TU file in the game folder and next to the patcher.

The patcher checks the TU file and all 5 game files (`default.xex` + 4 module DLLs) and the 9 `res` source files by hash before writing anything, keeps a `*.bak` of every original (never overwriting an existing backup), and writes the patched `.xex` files unencrypted and uncompressed (larger files, normal for RGH/JTAG). A file patched by 1.0, 2.0 or 2.1 (listed by hash in `old_out_sha1`) is rebuilt from its `.bak`.

## Files

| File | Purpose |
|---|---|
| `ds2_qol.py` | the patcher |
| `ds2_qol.bat` | drag-and-drop launcher for Windows |
| `ds2_qol.json` | patch data: TU hash, per-file hashes, and image patch runs |
| `dsdpkg.py` | reads and builds the game's `res/DSDnnn.bin` packages |
| `stfs.py`, `lzx.py`, `xexcommon.py`, `xexpatch.py`, `xexbuild.py`, `xexverify.py` | STFS, LZX, and XEX2 format support |

## Credits

XEX2, STFS, and LZX format details from the [xenia](https://github.com/xenia-project/xenia) project (ported, not run). The rebuilt `.xex` layout follows xsdk's `elf2xex`.
