# Technical notes

For players, everything you need is in the [README](README.md).

## What is patched

Title update 1.0.1.0 is built in: the patcher applies the title update to `default.xex` and the 4 module DLLs, so the title update must be disabled on the console afterwards. `default.xex`, `module/xbox360000.dll` (Arcade), `module/xbox360100.dll` (Deathsmiles IIX mode, "X" below) and `module/xbox360300.dll` (Arrange mode) get code changes; `module/xbox360200.dll` is the title-updated original.

The patcher output is byte-identical to the build tested on hardware (2.4 = training test 33).

### Full-screen mode (`default.xex`)

- The game's statically linked D3D scaler-parameter function (title update address `0x82191E40`, 2 callers) is wrapped by a small PowerPC cave at `0x825386C0`. When the zoom flag (`0x82B71700`) is 2, the cave crops the scaler's source rectangle by 1/8 on every side. The game itself draws nothing different.
- Arcade's GAME SETTING page gets a 13th row, FULL SCREEN, with a Japanese help line. The value is a padding byte of the Arcade settings record (`0x82B45910` + `0x5A`), which the game already saves, checksums and loads at boot. It is 0 (off) in existing saves.
- Once per frame, just before the screen swap (`0x82163468`), a routine in the cave at `0x8259A300` sets the flag. The zoom is on only if the option is on, the display is 4:3 (renderer `+0x89F4` = 0, the game's own test for the black bars) and the book select has the Arcade page open (`0x8260449C`: state `+8` = 7, page `+0x28` = `0x82609818`). When the flag changes, the scaler parameters are set again with the D3D function at `0x82192118`.
- The "settings changed?" test before the save on leaving OPTION (`0x821339B8`) now also looks at FULL SCREEN and ARRANGE MUSIC.
- Holding BACK at boot, the switch used up to 2.3, is gone.

### Arcade training (`default.xex` + `xbox360000.dll`)

- The training scene in `default.xex` is shared by all modes (mode 0/1/2, Arcade = 2). Its init (`0x82135AE0`) and item text/edit code get hooks so Arcade has its own 11-row option list (PLAYER TYPE, FIELD, STAGE, BOSS, POWER UP, ITEM, TOTAL ITEM, LIFE STOCK, BOMB STOCK, GAME START, EXIT) and field list (A, B, C, D, H, Final, H-Final). Cave: `0x82598000`.
- The Arcade menu's SCORE ATTACK row is replaced by TRAINING MENU (opens the training scene) and a REPLAY row is added (6 rows).
- In `xbox360000.dll` (cave at `0x881EC000`), play type 5 (training) applies the settings: every stage-order entry is set to the chosen field, each field starts in its normal chapter slot (stage-order vtable slot `0x28` + the stage load hook; H/Final preload the `music2` bank), the stage start (`0x8803E610`) sets item counters, power-up, lives and bombs instead of halving the total, and hides NOW LOADING. Character select is skipped (the select UI's curtain calls are replayed), the run starts without the chapter card (complete mode 2), and a clear ends the run the way X mode's training does.

### Boss start (Arcade)

With BOSS set to Boss, the stage start (hook at `0x880C3868`) runs only the stage's camera path and the enemy check, with no game steps or drawing, until the camera reaches the boss (path distance A 6815, B 10560, C 2787, D 4440). Enemies passed on the way are not created (hook on the create call `0x880369C0`); the boss is kept and created on arrival. Field D's boss is created by the camera path itself. If the boss isn't reached within 15 seconds or 20000 steps, the stage simply goes on from where it got to. H and Final are not supported.

### Boss start (X and Arrange)

The same method in `xbox360100.dll` / `xbox360300.dll` (scan calls at `0x88133DA8` / `0x88130F88`), for Fields A-F: path distance A 6815, B 10560, C 2787, D 4530, E 2909, F 5995. On a boss start, the opening talks of Fields A and D are left out, and the calls the game makes at the end of a talk are made instead. In `default.xex` (cave `0x82599400`), both training lists get a BOSS row under RANK, using a row id the mode has no use for (X 10, Arrange 9) and a spare word of the training settings (`ctx+0xC0`). The BOSS row has its own Japanese help line in all three modes. Final and Final EX are not supported.

### Arcade replays

Arcade already had a replay object (`pm+0x240C`, buffer `ctx+0x8128`) and shares the save/list UI with X mode (`DSAC` files), but it passed replay length 0 to ctx vfn `0x28` (`li r6,0` at `0x881B5AE4`), never entered the save hand-off state, and never opened replay blocks. The patch passes the length, routes the end of a normal run (state 8) through the hand-off state, restores X mode's two block calls (game task init and between stages, vfn 8), points the REPLAY row at the replay list (ranking scene subtype 3) and plays the chosen file with play type 2.

### Arrange music

- `default.xex`: the Arcade game settings get an ARRANGE MUSIC row. It uses the same settings byte as X mode (`+0x50`, copied to `ctx+0x508290` at run setup) and the same DLC flag (`ctx+0x508240`).
- `xbox360000.dll`: with the setting on and the DLC present, the scene loader (`0x881D52FC`) opens `DSD501/512/513/514.bin` instead of `DSD301/312/313/314.bin`. The character select song is an extra pair of sound bank resources (ids `0x413`/`0x414`) loaded with scene 2, and its start moves behind that load.
- The 4 new packages are built on the PC by `dsdpkg.py` from the player's own files: the Arcade package with its music banks replaced by those of the matching arrange package (`DSD052/053/054/058`); `DSD513` also gets the two select banks from `DSD056`. Sources and results are checked by SHA-1. No original `res` file is changed.

### Auto-fire

The RB/LB auto-fire pattern (RB 3 on/1 off, LB 1 on/3 off) is driven by a per-frame counter (`0x88307CE0`). During slowdown the game logic only reads input every other frame, always on the same phase, so it could see "off" every time. The counter now advances once per logic step. X and Arrange have the same fault and get the same fix (counters `0x8855334C` / `0x88543384`).

### Stage Clear card

The stage-end task loads the card's scene ("complete": 7 in X and Arrange, 6 in Arcade) and starts the card about 2 seconds later without checking that the load is over. The card update call in each module now goes through a wait in `default.xex` (`0x8259A280`): as long as the card hasn't started and the scene is still loading, it reports "running". After 900 frames it stops waiting and the card starts anyway.

## Command line

`python ds2_qol.py "path\to\game folder" ["path\to\TU file"]`. Without the second argument, the patcher looks for the TU file in the game folder and next to the patcher.

The patcher checks the TU file and all 5 game files (`default.xex` + 4 module DLLs) and the 9 `res` source files by hash before writing anything, keeps a `*.bak` of every original (never overwriting an existing backup), and writes the patched `.xex` files unencrypted and uncompressed (larger files, normal for RGH/JTAG). A file patched by 1.0, 2.0, 2.1, 2.2 or 2.3 (listed by hash in `old_out_sha1`) is rebuilt from its `.bak`.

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
