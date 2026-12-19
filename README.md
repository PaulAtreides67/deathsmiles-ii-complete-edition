# Deathsmiles IIX (Xbox 360) – Quality of Life patch

Deathsmiles IIX's Arcade mode always felt like an afterthought: no training mode, no replays, no arrange music, no Wide Mode for 4:3 screens, and auto-fire that sometimes gives up in the middle of a boss. This patch fixes all of that.

- **Training mode for Arcade.** Pick any stage, your character, power-up, items, lives and bombs, and practice it. You can also **start right at the boss**.
- **Replays for Arcade.** Save a replay after your run and watch it later from the Arcade menu.
- **Arrange music for Arcade.** Play Arcade mode with the arranged soundtrack (needs the game's arrange music DLC).
- **Auto-fire fix.** RB/LB auto-fire no longer stops working during slowdown.
- **Full-screen mode for 4:3 TVs.** Hold BACK while the game starts and the picture fills a 4:3 screen or CRT.

Everything was tested on a real Xbox 360.

## See it in action

| | |
|---|---|
| <img src="screens/boss_start.gif" width="400"><br>**New in 2.2:** set **BOSS** to **Boss** and go straight to the boss. | <img src="screens/boss_fields.gif" width="400"><br>It works on Fields A, B, C and D. |
| <img src="screens/training_menu.gif" width="400"><br>Clear it and you're back in the training menu, ready to pick the next one. | <img src="screens/training_restart.gif" width="400"><br>Pause to restart. If you started at the boss, you go back to the boss. |
| <img src="screens/replay_save.gif" width="400"><br>After a run, save your replay to one of 9 slots. | <img src="screens/replay_play.gif" width="400"><br>Pick a replay from the Arcade menu and watch it. |
| <img src="screens/arrange_music.gif" width="400"><br>Turning on **ARRANGE MUSIC** in the Arcade game settings. | <img src="screens/arcade_menu.png" width="400"><br>The Arcade menu now has **TRAINING MENU** and **REPLAY**. |

Recorded on a real Xbox 360. Loading times are cut short.

## What's new

### Training mode (Arcade)

Choose **TRAINING MENU** in the Arcade menu. It works like the training mode in Deathsmiles IIX mode, with options that fit Arcade:

| Option | What it does |
|---|---|
| PLAYER TYPE | The character you play. Character select is skipped. |
| FIELD | The stage: A, B, C, D, H, Final, or **H-Final** (H and then Final in one go, as in a normal game). |
| STAGE | For B, C and D: play it as the 2nd, 3rd or 4th stage. Stages get harder the later you play them. |
| BOSS | **Start** plays the stage from the beginning. **Boss** takes you straight to the boss. Available on Fields A, B, C and D; for H, Final and H-Final this row stays empty. |
| POWER UP | Start powered up or not. |
| ITEM | The item counter you start with. |
| TOTAL ITEM | The total item count you start with. |
| LIFE STOCK | Lives. |
| BOMB STOCK | Bombs. |
| GAME START | Play on the 1P or 2P side. |

The stage starts straight away with its own music, without the chapter title card (some stages still open with their short talk scene). When you clear it, you go back to the training menu. Pause the game for **RESUME**, **RESTART** or **PREVIOUS MENU**.

Options that Arcade has no use for (the extra characters and stages, and the laser gauge) aren't in the list.

### Replays (Arcade)

Play a normal Arcade game. When it ends, the game offers to save a replay, just like the other modes do. To watch it, choose **REPLAY** in the Arcade menu and press A on the replay.

The online **SCORE ATTACK** entry, which needed Xbox Live, is no longer in the Arcade menu.

### Arrange music (Arcade)

In the Arcade menu, go to **OPTION**, then **GAME SETTING**, and turn **ARRANGE MUSIC** on. Arcade mode then plays the arranged soundtrack from Deathsmiles IIX mode, from the character select onwards. Turn it off to get the normal Arcade music back. Use **FILE SAVE** in the OPTION menu to keep your choice for next time.

You need the game's **arrange music DLC** installed, just like in Deathsmiles IIX mode. Without it, the setting stays off.

### Auto-fire fix

In the original game, RB/LB auto-fire sometimes stops in Arcade mode, mostly in bosses with heavy slowdown. Holding the button then fires the focus shot, and you have to tap RT/LT instead. The patch fixes this.

### Full-screen mode for 4:3 TVs

**You only need this if you play on a 4:3 screen, such as a CRT at 480i. On an HD TV, leave it off.**

Many of Cave's Xbox 360 games have a "Wide Mode" for 4:3 screens. Deathsmiles IIX doesn't, so on a 4:3 TV you get a small widescreen picture with black bars, and Arcade mode is tiny with bars all around.

- **Hold BACK while the game starts** (on any controller) and keep holding it until the title screen. The picture fills the screen, with no black bars. A thin strip is cut off the left and right edges.
- **Start without holding BACK** and the game looks the way it always did. Your choice lasts until you turn the game off.
- In Arcade mode you can fine-tune the picture with the game's own screen settings.

Known issue: while the zoom is on, the Xbox Guide is enlarged too. It still looks fine.

Taken on a real Xbox 360 at 480p 4:3. Normal picture on the left, BACK held at startup on the right:

| | Normal | Full screen |
|---|---|---|
| Title screen | <img src="screens/title_off.png" width="400"> | <img src="screens/title_on.png" width="400"> |
| Deathsmiles IIX / Arrange mode | <img src="screens/iix_off.png" width="400"> | <img src="screens/iix_on.png" width="400"> |
| Arcade mode | <img src="screens/arcade_off_full.png" width="400"> | <img src="screens/arcade_on.png" width="400"> |

Tested at 480p over HDMI and at 480i over SCART.

## What you need

- An **RGH/JTAG** Xbox 360 that runs the game from extracted files: a `default.xex` file, a `module` folder and a `res` folder.
- **Your own copy of the game.** This download contains no game files. The patcher changes the files you already have.
- The game's title update file, `TU_11LK1UP_0000004000000.0000000000081`. You'll find it on your console in `Content\0000000000000000\435A07D9\000B0000\`.
- For the arrange music only: the game's arrange music DLC, installed on your console.
- A Windows PC with **Python 3** ([python.org](https://www.python.org/downloads/)). When you install it, tick **"Add python.exe to PATH"**.

## How to install

1. **First time only:** open Command Prompt, type `pip install pycryptodome` and press Enter.
2. Download `ds2_qol-2.2.zip` from the [Releases](../../releases) page and unzip it.
3. Copy the whole game folder (about 1.2 GB) from your console to your PC, and put the title update file inside it.
4. Drag the game folder onto **`ds2_qol.bat`**. Wait until it says `Patched ... file(s)`.
5. Copy `default.xex` and the `module` folder back to your console, replacing the old ones. Also copy the 4 new files `DSD501.bin`, `DSD512.bin`, `DSD513.bin` and `DSD514.bin` from the `res` folder into `res` on your console.
6. In Aurora or FSD, **turn off the title update** for Deathsmiles IIX. The patched game already includes it.

**Already using version 1.0, 2.0 or 2.1?** Just run the new patcher on the same folder, then do step 5 again. It rebuilds the files from the originals it saved last time (the `.bak` files), so keep those. Coming from 2.1, you only need to copy `default.xex` and the `module` folder; the 4 `DSD` files haven't changed.

## If something goes wrong

- If one of your files isn't the version the patcher expects, it changes **nothing** and tells you which file is wrong.
- Running it a second time is safe. It just says "already patched".
- **To undo it:** your original files are kept next to the new ones, ending in `.bak`. Rename them back, then turn the title update on again. You can also delete the 4 new files in `res` (`DSD501`, `DSD512`, `DSD513`, `DSD514`).

## Credits

- Deathsmiles IIX © CAVE. This is an unofficial fan patch, not connected with CAVE or Microsoft.
- Thanks to the [Xenia](https://github.com/xenia-project/xenia) project, whose work on Xbox 360 file formats made the patcher possible.

How the patch works, for developers: see [TECHNICAL.md](TECHNICAL.md).

## License

The patcher is free to use and share under the MIT license (see `LICENSE`). No game files are included.
