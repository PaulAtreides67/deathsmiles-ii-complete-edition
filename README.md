# Deathsmiles IIX (Xbox 360) – Quality of Life patch

Deathsmiles IIX's Arcade mode always felt like an afterthought: no training mode, no replays, no arrange music, no Wide Mode for 4:3 screens, and auto-fire that sometimes gives up in the middle of a boss. This patch fixes all of that.

- **Training mode for Arcade.** Pick a stage, character, power-up, items, lives and bombs, then start practicing.
- **Boss practice in every mode.** The training menus of Arcade, Deathsmiles IIX and Arrange mode can now **start you right at the boss**.
- **Replays for Arcade.** Save a replay after your run and watch it later from the Arcade menu.
- **Arrange music for Arcade.** Play Arcade mode with the arranged soundtrack (needs the game's arrange music DLC).
- **Auto-fire fix.** RB/LB auto-fire no longer stops working during slowdown, in any of the three modes.
- **Stage Clear screen fix.** The pictures on the Stage Clear screen no longer show up late, in any of the three modes.
- **Full-screen Arcade for 4:3 TVs.** Turn on FULL SCREEN in the Arcade options and the picture fills a 4:3 screen or CRT.

Everything was tested on a real Xbox 360.

## See it in action

| | |
|---|---|
| **Arcade training mode**<br><img src="screens/training.gif" width="400"><br>Set up your practice run and play. | **Arcade replays**<br><img src="screens/replays.gif" width="400"><br>Pick a saved run from the Arcade menu and watch it. |
| **Arrange music in Arcade**<br><img src="screens/arrange_music.gif" width="400"><br>One setting switches Arcade to the arranged soundtrack. | **Auto-fire fix**<br><img src="screens/auto_fire.gif" width="400"><br>RB/LB auto-fire keeps going, even when the screen fills up. |
| **Full-screen Arcade on 4:3 TVs (480i/480p)**<br><img src="screens/full_screen.gif" width="400"><br>Turn on FULL SCREEN in the options and the black bars are gone. The other modes look the same as always. | **Boss practice in every mode**<br><img src="screens/boss_practice.gif" width="400"><br>Straight from the training menu to the boss, here in Deathsmiles IIX mode. |

Recorded on a real Xbox 360, with loading times cut. The 4:3 clip was recorded at 480p. You'll find before and after photos [further down](#full-screen-mode-for-43-tvs-arcade).

## What's new

### Training mode (Arcade)

Choose **TRAINING MENU** in the Arcade menu. It works just like the one in Deathsmiles IIX mode, with options suited to Arcade:

| Option | What it does |
|---|---|
| PLAYER TYPE | The character you play. Character select is skipped. |
| FIELD | The stage: A, B, C, D, H, Final, or **H-Final** (H and then Final in one go, as in a normal game). |
| STAGE | For B, C and D: play it as the 2nd, 3rd or 4th stage. Stages get harder the later you play them. |
| BOSS | **Start** plays the stage from the beginning. **Boss** takes you straight to the boss. Available on Fields A, B, C and D, but not on H, Final or H-Final. |
| POWER UP | Start powered up or not. |
| ITEM | The item counter you start with. |
| TOTAL ITEM | The total item count you start with. |
| LIFE STOCK | Lives. |
| BOMB STOCK | Bombs. |
| GAME START | Play on the 1P or 2P side. |

The stage starts right away with its own music and no chapter title card, though some stages still open with a short conversation. When you clear it, you go back to the training menu. Pausing the game gives you **RESUME**, **RESTART** or **PREVIOUS MENU**.

Options that don't apply to Arcade (the extra characters and stages, and the laser gauge) are left out.

### Boss practice (Deathsmiles IIX and Arrange mode)

The training menus of these two modes have a new **BOSS** row as well. Leave it on **Start** to play the stage from the beginning, or set it to **Boss** to go straight to the boss. It works on Fields A to F, but not on Final or Final EX.

### Replays (Arcade)

Play a normal Arcade game. When it ends, the game offers to save a replay, just like the other modes do. To watch it, choose **REPLAY** in the Arcade menu and press A on the replay.

The online **SCORE ATTACK** entry, which needed Xbox Live, is no longer in the Arcade menu.

### Arrange music (Arcade)

In the Arcade menu, go to **OPTION**, then **GAME SETTING**, and turn **ARRANGE MUSIC** on. Arcade mode then plays the arranged soundtrack from Deathsmiles IIX mode, starting from the character select screen. Turn it off to get the normal Arcade music back. Your choice is saved when you leave the OPTION menu.

You need the game's **arrange music DLC** installed, just like in Deathsmiles IIX mode. Without it, the setting stays off.

### Auto-fire fix

In the original game, RB/LB auto-fire sometimes cuts out, mostly during boss fights with heavy slowdown. Holding the button then fires the focus shot, so you have to tap RT/LT instead. The patch fixes this in Arcade, Deathsmiles IIX and Arrange mode.

### Stage Clear screen fix

In the original game, the Stage Clear screen sometimes starts before its pictures have loaded, so the letters fly in over a black screen and the picture pops in late. Now the game waits until everything is loaded. If loading is slow, the screen stays black a little longer, then the full animation plays. This applies to Arcade, Deathsmiles IIX and Arrange mode.

### Full-screen mode for 4:3 TVs (Arcade)

**This is for 4:3 screens, such as a CRT at 480i. It has no effect on a widescreen TV.**

Many of Cave's Xbox 360 games have a "Wide Mode" for 4:3 screens. Deathsmiles IIX doesn't, so on a 4:3 TV, Arcade mode is shown as a tiny picture surrounded by black bars.

- In the Arcade menu, go to **OPTION**, then **GAME SETTING**, and turn **FULL SCREEN** on. The picture fills the screen right away, with no black bars. In the menus, a thin strip is cut off the left and right edges.
- Your choice is saved when you leave the OPTION menu, so you only have to set it once.
- It only affects Arcade mode. The title screen, Deathsmiles IIX mode and Arrange mode look the same as always, and full screen comes back on its own the next time you open Arcade.
- You can still fine-tune the picture with the game's own SCREEN ADJUST and SCREEN SIZE settings.

**Upgrading from 2.3 or older?** Holding BACK while the game starts no longer does anything. Use the new option instead.

Known issue: the Xbox Guide is also enlarged while full screen is on, but it still looks fine.

Arcade mode on a real Xbox 360 at 480p 4:3:

| Normal | Full screen |
|---|---|
| <img src="screens/arcade_off_full.png" width="400"> | <img src="screens/arcade_on.png" width="400"> |

The new option was tested at 480p with the console set to 4:3. Earlier versions used the same zoom and also worked at 480i over SCART.

## What you need

- An **RGH/JTAG** Xbox 360 that runs the game from extracted files: a `default.xex` file, a `module` folder and a `res` folder.
- **Your own copy of the game.** This download contains no game files. The patcher changes the files you already have.
- The game's title update file, `TU_11LK1UP_0000004000000.0000000000081`. You'll find it on your console in `Content\0000000000000000\435A07D9\000B0000\`.
- For the arrange music only: the game's arrange music DLC, installed on your console.
- A Windows PC with **Python 3** ([python.org](https://www.python.org/downloads/)). When you install it, tick **"Add python.exe to PATH"**.

## How to install

1. **First time only:** open Command Prompt, type `pip install pycryptodome` and press Enter.
2. Download `ds2_qol-2.4.zip` from the [Releases](../../releases) page and unzip it.
3. Copy the whole game folder (about 1.2 GB) from your console to your PC, and put the title update file inside it.
4. Drag the game folder onto **`ds2_qol.bat`**. Wait until it says `Patched ... file(s)`.
5. Copy `default.xex` and the `module` folder back to your console, replacing the old ones. Also copy the 4 new files `DSD501.bin`, `DSD512.bin`, `DSD513.bin` and `DSD514.bin` from the `res` folder into `res` on your console.
6. In Aurora or FSD, **turn off the title update** for Deathsmiles IIX. The patched game already includes it.

**Already using an older version of this patch?** Just run the new patcher on the same folder, then do step 5 again. It rebuilds the files from the originals it saved last time (the `.bak` files), so don't delete those. If you're coming from 2.3, you only need to copy `default.xex`. If you're coming from 2.1 or 2.2, copy `default.xex` and the `module` folder. The 4 `DSD` files haven't changed since 2.1.

## If something goes wrong

- If one of your files isn't the version the patcher expects, it changes **nothing** and tells you which file is wrong.
- Running it a second time is safe. It just says "already patched".
- **To undo it:** your original files are kept next to the new ones, ending in `.bak`. Rename them back, then turn the title update on again. You can also delete the 4 new files in `res` (`DSD501`, `DSD512`, `DSD513`, `DSD514`).

## Credits

- Deathsmiles IIX © CAVE. This is an unofficial fan patch, not affiliated with CAVE or Microsoft.
- Thanks to the [Xenia](https://github.com/xenia-project/xenia) project, whose work on Xbox 360 file formats made the patcher possible.

How the patch works, for developers: see [TECHNICAL.md](TECHNICAL.md).

## License

The patcher is free to use and share under the MIT license (see `LICENSE`). No game files are included.
