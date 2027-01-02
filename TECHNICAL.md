# Technical notes

For players, everything you need is in the [README](README.md).

## What is patched

Title update 1.0.1.0 is built in: the patcher applies the title update to `default.xex` and the 4 module DLLs, so the title update must be disabled on the console afterwards. `default.xex`, `module/xbox360000.dll` (Arcade), `module/xbox360100.dll` (Deathsmiles IIX mode, "X" below) and `module/xbox360300.dll` (Arrange mode) get code changes, and `module/xbox360200.dll` (Tsukaima Race) has its editor unlocked.

The patcher output is byte-identical to the build tested on hardware (4.1 = test 88).

### Full-screen mode (`default.xex`)

- The game's statically linked D3D scaler-parameter function (title update address `0x82191E40`, 2 callers) is wrapped by a small PowerPC cave at `0x825386C0`. When the zoom flag (`0x82B71700`) is 2, the cave crops the scaler's source rectangle by 1/8 on every side. The game itself draws nothing different.
- Arcade's GAME SETTING page gets a 13th row, FULL SCREEN, with a Japanese help line. The value is a padding byte of the Arcade settings record (`0x82B45910` + `0x5A`), which the game already saves, checksums and loads at boot. It is 0 (off) in existing saves.
- Once per frame, just before the screen swap (`0x82163468`), a routine in the cave at `0x8259A300` sets the flag. The zoom is on only if the option is on, the display is 4:3 (renderer `+0x89F4` = 0, the game's own test for the black bars) and the book select has the Arcade page open (`0x8260449C`: state `+8` = 7, page `+0x28` = `0x82609818`). When the flag changes, the scaler parameters are set again with the D3D function at `0x82192118`.
- The "settings changed?" test before the save on leaving OPTION (`0x821339B8`) now also looks at FULL SCREEN and ARRANGE MUSIC.
- Holding BACK at boot, the switch used up to 2.3, is gone.

### Arcade training (`default.xex` + `xbox360000.dll`)

- The training scene in `default.xex` is shared by all modes (mode 0/1/2, Arcade = 2). Its init (`0x82135AE0`) and item text/edit code get hooks so Arcade has its own 11-row option list (PLAYER TYPE, FIELD, STAGE, BOSS, POWER UP, ITEM, TOTAL ITEM, LIFE STOCK, BOMB STOCK, GAME START, EXIT) and field list (A, B, C, D, H, Final, H-Final). Cave: `0x82598000`.
- The Arcade menu gets a TRAINING MENU row that opens the training scene (6 rows: START 1P SIDE PLAY, OFFLINE RANKING, TRAINING MENU, SCORE ATTACK, OPTION, EXIT). SCORE ATTACK is the stock online menu; versions 2.0 to 3.1 had a REPLAY row in its place.
- In `xbox360000.dll` (cave at `0x881EC000`), play type 5 (training) applies the settings: every stage-order entry is set to the chosen field, each field starts in its normal chapter slot (stage-order vtable slot `0x28` + the stage load hook; H/Final preload the `music2` bank), the stage start (`0x8803E610`) sets item counters, power-up, lives and bombs instead of halving the total, and hides NOW LOADING. Character select is skipped (the select UI's curtain calls are replayed), the run starts without the chapter card (complete mode 2), and a clear ends the run the way X mode's training does.

### Follett and Rosa in Arcade (`xbox360000.dll`)

- The Arcade module gets 10 extra 64 KB pages (`0x88D70000`-`0x88E0FFFF`), most of them with the two girls' shot, familiar and character code and data. They are taken from the player's own `xbox360100.dll` (X mode) and relocated; item kinds, ring rules, draw-item offsets and lock-on behaviour are changed to Arcade's.
- Tables per character become 6 entries long (select, voices, portraits, map figures, score card, ranking, endings). Talks and endings are X mode's scripts converted to Arcade's commands. Their bombs use X mode's pictures and colours.
- New resource packages: `DSD521` (scene 3, normal music), `DSD501` (scene 3, arrange music), `DSD522` (character select), `DSD523` (sound bank with the name entry song).

### Arcade loop (`xbox360000.dll`)

- The pages of the arcade's loop are still in the module: loading screen, ranking, CAVE logo, opening, title and the "Demonstration" banner. The console version never opens them. START in the Arcade menu now starts a loop that opens them in the arcade's order, with the coin line set to FREE PLAY.
- The four demo recordings are in the module too, but in the wrong byte order. They play with the default options, as they were recorded. The player's own options are set again before a game.
- Four pictures these pages need are not on the disc (`title_0`, `title_1`, `stage_clear_2`, `stage_clear_illust_5`). They come from the arcade version and are part of scene 3 (`DSD501`, `DSD521`).
- Ranking cards: the arcade draws each card into a texture and puts it on a turning box. Here the finished card's sprites are moved and scaled to the same place, and the room is drawn over them to fade them out.
- Since 4.1 the ranking page has six cards instead of four (code at `0x881EF240`). Six cards don't fit at the arcade's size, so the group view is drawn at 3/4 of it. The demos still use only the four recorded characters. The layer step between neighbouring cards is 6 instead of 10 (`0x881A6838`, `0x881A6C24`): with six cards, a step of 10 gives the farthest card a negative layer, which the engine refuses without ever freeing the sprites.
- Curtain: the way it travels was 1.5 times too long for the number of frames (`0x881C4760`, `0x881C47A8`, `0x881C4804`), so it moved too fast. It also stays closed as long as in the arcade.
- The console version left out the drawing of the "ENEMY" edge arrows and of the RANK / 1ST / 2ND lines on the title. Both are back.
- The three initials are stored in the ranking and replay records (record `+0x18` = marker, `+0x1A` = letters).

### Name entry

Cave's original artwork for Rosa's card has no name on it. Since 4.1, ROSA is put together from the letters on Casper's and Follett's cards, in the Arcade picture (`fr_card_rosa.dds` in `DSD501` and `DSD521`) and in the one for X and Arrange (`score_card_rosa_00.dds` in `DSD524`).

The stock entry scene is still in the module, but the console version jumps over it (card scene state 2 -> 3). It is entered again, and the board, the turning cards and the letter animation are drawn as sprites, because the original's shader file is not on the disc. The portraits on the finished cards are drawn 1:1 from larger pictures, because the enlarged card takes the nearest pixel.

X and Arrange have the same scene with the same jump, so they get the same entry (`xbox360100.dll` and `xbox360300.dll` each get one extra code page and one extra data page). Their packages are `DSD524` (`DSD007` plus the board's pictures and Rosa's edited card), `DSD525` and `DSD526` (`DSD049` / `DSD052` with the name entry song). The stock scene draws 3000 snowflakes per frame, most of them hidden behind the room or the first card. Those are now skipped, which brings the screen back to full speed.

### Gallery (`default.xex`)

A row in the EXTRA menu with its own small scene. `res/gallery.bin` holds 51 DXT5 pictures (byte pairs swapped, each at a multiple of 4096), read one at a time in strips into one 2624 x 1456 texture. `res/galpic.bin` is the scene's package. B pressed while the package loads is remembered, and the scene closes as soon as the load is over. Since 4.0 the scene uses the menu's background, font, help strip and sounds (code at `0x8259E000`).

### Level editor (`xbox360200.dll`)

The title menu's switch always had a case for the editor, but the cursor couldn't reach it. Maps are byte-swapped on load and save, and TEST PLAY uses the map in memory. Files: `mini01_res\res\minigame\mini_mapdata_<n>.dat`; the folder has to exist, so the patcher creates it.

### Boss start (Arcade)

With BOSS set to Boss, the stage start (hook at `0x880C3868`) runs only the stage's camera path and the enemy check, with no game steps or drawing, until the camera reaches the boss (path distance A 6815, B 10560, C 2787, D 4440). Enemies passed on the way are not created (hook on the create call `0x880369C0`); the boss is kept and created on arrival. Field D's boss is created by the camera path itself. If the boss isn't reached within 15 seconds or 20000 steps, the stage simply goes on from where it got to. H and Final are not supported.

### Boss start (X and Arrange)

The same method in `xbox360100.dll` / `xbox360300.dll` (scan calls at `0x88133DA8` / `0x88130F88`), for Fields A-F: path distance A 6815, B 10560, C 2787, D 4530, E 2909, F 5995. On a boss start, the opening talks of Fields A and D are left out, and the calls the game makes at the end of a talk are made instead. In `default.xex` (cave `0x82599400`), both training lists get a BOSS row under RANK, using a row id the mode has no use for (X 10, Arrange 9) and a spare word of the training settings (`ctx+0xC0`). The BOSS row has its own Japanese help line in all three modes. Final and Final EX are not supported.

### Arcade replays

Arcade already had a replay object (`pm+0x240C`, buffer `ctx+0x8128`) and shares the save/list UI with X mode (`DSAC` files), but it passed replay length 0 to ctx vfn `0x28` (`li r6,0` at `0x881B5AE4`), never entered the save hand-off state, and never opened replay blocks. The patch passes the length, routes the end of a normal run (state 8) through the hand-off state, and restores X mode's two block calls (game task init and between stages, vfn 8).

OFFLINE RANKING (menu state 8, `0x8213AB34`) opens the submenu X and Arrange already use (`0x82605890`: RANKING, REPLAY, EXIT). Its REPLAY row is the ranking scene with subtype 2, which lists the local `DSACREPLAY` files and has no Xbox Live checks. Versions 2.0 to 3.1 used the online menu's list (subtype 3) and answered its sign-in and "user content" checks with yes.

The Arcade module read some fields of new objects without ever setting them (in the bomb object, `+0x2FC` and `+0x1B0E`, and word 0 of the object request set up at `0x88073320`), so a replay could take a different path than the recording. Since 3.3 the module's allocator (`0x881D8C3C`) returns cleared memory and the request word is set to 0. X and Arrange set these fields themselves.

### Arrange music

- `default.xex`: the Arcade game settings get an ARRANGE MUSIC row. It uses the same settings byte as X mode (`+0x50`, copied to `ctx+0x508290` at run setup) and the same DLC flag (`ctx+0x508240`).
- `xbox360000.dll`: with the setting on and the DLC present, the scene loader (`0x881D52FC`) opens `DSD501/512/513/514.bin` instead of `DSD301/312/313/314.bin`. The character select song is an extra pair of sound bank resources (ids `0x413`/`0x414`) loaded with scene 2, and its start moves behind that load.
- The packages are the Arcade ones with their music banks replaced by those of the matching arrange package (`DSD052/053/054/058`); `DSD513` also gets the two select banks from `DSD056`.

### Auto-fire

The RB/LB auto-fire pattern (RB 3 on/1 off, LB 1 on/3 off) is driven by a per-frame counter (`0x88307CE0`). During slowdown the game logic only reads input every other frame, always on the same phase, so it could see "off" every time. The counter now advances once per logic step. X and Arrange have the same fault and get the same fix (counters `0x8855334C` / `0x88543384`).

### Stage Clear card

The stage-end task loads the card's scene ("complete": 7 in X and Arrange, 6 in Arcade) and starts the card about 2 seconds later without checking that the load is over. The card update call in each module now goes through a wait in `default.xex` (`0x8259A280`): it stays inside (sleep, loader pump, ask again) until the scene is loaded, so the wait takes no game step and replays stay in step. Versions 2.3 and 2.4 used up game steps here, which shifted the input of replays.

## How the files are built

- `ds2_patch.json`: for each program file the changed bytes against the title-updated image. For the files with extra pages (`xbox360000.dll`, `xbox360100.dll`, `xbox360300.dll`) also the pieces copied from the player's own modules ("copies") and the header changes.
- `ds2_data.bin` (a zip with `files.json` and `new.bin`): each `res` file as a list of pieces. `f` = part of a game file, `p` = part of an unpacked picture inside a game file, `n` = new data. It is 26 MB, so it is not in the repository: take it from the source zip on the Releases page.
- The title update, every source `res` file and every result are checked by SHA-1. A source program file is checked by its signature digest and the SHA-1 of its image after the title update. If a check fails, no file in the output folder is added or replaced. If moving the finished files into place fails, the folder can hold old and new files together.

## Running from source

`pip install pycryptodome`, then `python ds2_complete.py "path\to\game folder" ["path\to\TU file"]`. The game folder is only read; the result goes into `COPY TO XBOX` next to the script. For program files patched by 1.0 to 2.4 (listed by hash in `old_out_sha1`), the originals are read from the `.bak` files.

The `.exe` is made with PyInstaller:

`pyinstaller --onefile --console --name "Deathsmiles II Patcher" --add-data "ds2_patch.json;." --add-data "ds2_data.bin;." ds2_complete.py`

## Files

| File | Purpose |
|---|---|
| `ds2_complete.py` | the patcher |
| `ds2_patch.json` | patch data of the program files |
| `ds2_data.bin` | patch data of the `res` files (Releases page only) |
| `respatch.py` | puts the files together |
| `dsdpkg.py` | reads the game's `res/DSDnnn.bin` packages and unpacks their files |
| `stfs.py`, `lzx.py`, `xexcommon.py`, `xexpatch.py`, `xexbuild.py`, `xexverify.py` | STFS, LZX, and XEX2 format support |

## Credits

XEX2, STFS, and LZX format details from the [xenia](https://github.com/xenia-project/xenia) project (ported, not run). The LZX decoder is a port of libmspack's. The rebuilt `.xex` layout follows xsdk's `elf2xex`.
