<p align="center"><img src="screens/logo.png" width="560" alt="Deathsmiles II Complete Edition"></p>

# Deathsmiles II Complete Edition (Xbox 360)

A fan patch that turns **Deathsmiles IIX** into the version it always should have been: all six girls in Arcade mode, a real training mode, working replays, a big art gallery and a long list of fixes.

**[Download the patcher](../../releases/latest)** · [How to install](#how-to-install) · [Something went wrong?](#if-something-goes-wrong)

- **Follett and Rosa in Arcade mode**, with their own dialogue, bombs and endings.
- **The arcade machine's own start-up and demo loop**: rankings, opening, title screen and demo play, just like in the arcade.
- **Training mode for Arcade**, and **boss practice in every mode**.
- **Arcade replays** that you can save and watch, no Xbox Live needed.
- **The arcade's name entry screen** is back in Arcade, Deathsmiles IIX and Arrange mode, with its music and animations.
- **Gallery** with 51 pictures, including 40 from the official art book.
- **Level editor for Tsukaima Race**, hidden on the disc by Cave and now unlocked.
- **Arrange music for Arcade** (needs the game's arrange music DLC).
- **Fixes** for auto-fire, replays and the Stage Clear screen.
- **Full-screen Arcade for 4:3 TVs.**

Tested on a real Xbox 360.

## See it in action

| | |
|---|---|
| **Follett and Rosa in Arcade**<br><img src="screens/follett_rosa.gif" width="400"><br>Pick them on the character select screen like everyone else. | **Name entry**<br><img src="screens/initials.gif" width="400"><br>Enter your initials the way you do in the arcade. |
| **Gallery**<br><img src="screens/gallery.gif" width="400"><br>Zoom in on all 51 pictures. | **Tsukaima Race level editor**<br><img src="screens/level_editor.gif" width="400"><br>Change a level, then play it right away. |
| **Arcade training mode**<br><img src="screens/training.gif" width="400"><br>Set up your practice run and play. | **Boss practice in every mode**<br><img src="screens/boss_practice.gif" width="400"><br>Straight from the training menu to the boss. |
| **Arcade replays**<br><img src="screens/replays.gif" width="400"><br>Open OFFLINE RANKING, then REPLAY, and watch a saved run. | **Arrange music in Arcade**<br><img src="screens/arrange_music.gif" width="400"><br>One setting switches Arcade to the arranged soundtrack. |
| **Auto-fire fix**<br><img src="screens/auto_fire.gif" width="400"><br>RB/LB auto-fire keeps going, even when the screen fills up. | **Full-screen Arcade on 4:3 TVs**<br><img src="screens/full_screen.gif" width="400"><br>Turn on FULL SCREEN and the black bars are gone. |

Recorded on a real Xbox 360, with loading times cut. The gallery clip is from an older version: the gallery has a new look since 4.0.

## What you need

- An **RGH/JTAG** Xbox 360.
- **Your own copy of Deathsmiles IIX**, extracted to a folder with `default.xex`, `module` and `res` in it.
- The game's **title update**, a small file called `TU_11LK1UP_0000004000000.0000000000081`. It's on your console in `Content\0000000000000000\435A07D9\000B0000\`.
- A Windows PC. You don't need to install anything on it.

## How to install

1. **Download** the zip from the [Releases](../../releases/latest) page and unzip it.
2. **Copy the game folder** from your console to your PC, and put the title update file inside it.
3. **Drag the game folder onto `Deathsmiles II Patcher.exe`** and wait for "Done!". It only takes a moment.
4. **Copy everything inside the new `COPY TO XBOX` folder** over the game on your console, replacing the old files.
5. In Aurora or FSD, **turn off the title update** for Deathsmiles IIX. The patched game already includes it.

That's it. The patcher never changes the game folder on your PC, so keep it as your backup.

**Upgrading from 3.0 or later?** Run the new patcher on the same original game folder you used last time, then copy the new `COPY TO XBOX` folder over the game again. To save time, you can copy just these files from `COPY TO XBOX`, keeping them in the same folders:

- **From 4.0:** `module\xbox360000.dll`, `res\DSD501.bin`, `res\DSD521.bin` and `res\DSD524.bin`.
- **From 3.1, 3.2 or 3.3:** the same four files, plus `default.xex` and `res\galpic.bin`.
- **From 3.0:** copy everything.

**Upgrading from 1.0 to 2.4?** Run the new patcher on the folder you patched last time, then copy everything inside `COPY TO XBOX` over the game on your console. The patcher uses the `.bak` files in your folder, so don't delete them. If you no longer have those, use a fresh, unpatched copy from your game disc.

Upgrading doesn't affect your saves.

## If something goes wrong

- **Windows says it protected your PC.** That happens with small programs that aren't signed. Click **More info**, then **Run anyway**. You can also run the patcher from its source code, see [TECHNICAL.md](TECHNICAL.md).
- **"... is not the original file"**: the patcher needs untouched files from the game disc. Make a fresh copy of the game and try again.
- **"The title update file is missing"**: put the `TU_11LK1UP...` file into the game folder, next to `default.xex`.
- **The game doesn't start, or nothing has changed:** check that the title update is turned off, and that you copied the `module` and `res` folders as well as `default.xex`.
- **To undo the patch:** copy your original game folder back to the console and turn the title update on again.

## What's new in detail

### Follett and Rosa (Arcade)

The two girls who were missing from Arcade mode are now on the character select screen, in one-player and two-player games. They have their own dialogue, bombs, endings, score cards and ranking pages, and their shots follow Arcade's scoring rules.

The original game never put a name on Rosa's score card. Since version 4.1 it says ROSA at the bottom, in the same lettering as the other girls' cards. You'll see it in Arcade, Deathsmiles IIX and Arrange mode.

### The arcade loop (Arcade)

Since version 4.0, **START 1P SIDE PLAY** starts Arcade mode the way the arcade machine does. After the loading screen you see the rankings, the CAVE logo, the opening, the title screen and a demo, and then it starts over with another character's demo. It's set to free play, so you can start a game whenever you like.

| Button | What it does |
|---|---|
| START | Start a game |
| A | Skip the rankings, the logo and the opening, and go to the title screen |
| BACK | Return to the Arcade menu |

New in 4.1: **Follett and Rosa are in the loop's Score Ranking too.** All six girls are on the ranking page, and each one has her own top ten. The demo still features only the arcade's original four girls.

When your game is over, the loop carries on. The title screen shows the difficulty and the scores you need for an extra life.

A few more things now match arcade version 4.00:

- The striped curtain after you press START moves at the arcade's speed.
- The "ENEMY" arrows at the edge of the screen are back.
- The rankings keep the initials you enter. Older scores without initials are listed as BLZ, and the scores themselves don't change.
- The score card and the rankings say CLEAR when you finish a run.

### Name entry (Arcade, Deathsmiles IIX and Arrange mode)

The console version skips the arcade's name entry screen. It's back after your run, with the letter board, the timer, the music and the animations of the arcade game. Since version 3.1 you get it in all three modes, and the character portraits on Arcade's score cards are sharper.

### Gallery

Open **EXTRA** and choose **GALLERY**. Since version 4.0 it looks and sounds like the game's other menus. All 51 pictures are open from the start: 11 from the game and 40 from the official art book.

| Button | What it does |
|---|---|
| A | Next picture |
| Left / Right | Previous / next picture |
| LB / RB (hold) | Zoom out / in |
| D-pad or left stick | Move around while zoomed in |
| X | Show the whole picture again |
| Y | Show the picture alone on the whole screen, or go back |
| B | Back to the menu, even while the gallery is still loading |

### Tsukaima Race level editor

In **TUKAIMA RACE**, choose **EDIT MODE**. Cave's own level editor was on the disc all along, but no menu led to it. You can change any level, save it and try it with TEST PLAY. The normal game, its scores and its replays always use the original levels.

### Training mode (Arcade)

Choose **TRAINING MENU** in the Arcade menu.

| Option | What it does |
|---|---|
| PLAYER TYPE | The character you play, Follett and Rosa included. Character select is skipped. |
| FIELD | The stage: A, B, C, D, H, Final, or **H-Final** (H and then Final in one go, as in a normal game). |
| STAGE | For B, C and D: play it as the 2nd, 3rd or 4th stage. Stages get harder the later you play them. |
| BOSS | **Start** plays the stage from the beginning. **Boss** takes you straight to the boss. Available on Fields A, B, C and D, but not on H, Final or H-Final. |
| POWER UP | Start powered up or not. |
| ITEM | The item counter you start with. |
| TOTAL ITEM | The total item count you start with. |
| LIFE STOCK | Lives. |
| BOMB STOCK | Bombs. |
| GAME START | Play on the 1P or 2P side. |

The stage starts right away. When you clear it, you go back to the training menu. Pausing the game gives you **RESUME**, **RESTART** or **PREVIOUS MENU**.

### Boss practice (Deathsmiles IIX and Arrange mode)

The training menus of these two modes have a new **BOSS** row as well. Leave it on **Start** to play the stage from the beginning, or set it to **Boss** to go straight to the boss. It works on Fields A to F, but not on Final or Final EX.

### Replays (Arcade)

When an Arcade game ends, the game offers to save a replay, just like the other modes do. To watch it, choose **OFFLINE RANKING** in the Arcade menu, then **REPLAY**, and press A on the replay. You don't need to be signed in to Xbox Live.

This is the same place where Deathsmiles IIX and Arrange mode keep their replays. Up to version 3.1, Arcade had its own REPLAY entry in the Arcade menu instead. Replays you saved with those versions are still there.

Since version 4.0, the list shows your initials next to each new Arcade replay. Replays saved with an older version don't have them.

Replays no longer go out of step on the map after a Stage Clear screen, in any mode. Replays recorded with version 2.3 or 2.4 of this patch can still have that problem, because the mistake is in the recording.

Version 3.3 fixes two more faults that could make an Arcade replay drift away from the run you played. Arcade replays saved with an older version still open, but some of them may play out differently now.

The online **SCORE ATTACK** entry is back in the Arcade menu since version 3.2. It works as it does in the original game, so it needs a connection to Xbox Live.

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

Known issue: the Xbox Guide is also enlarged while full screen is on, but it still looks fine.

Arcade mode on a real Xbox 360 at 480p 4:3:

| Normal | Full screen |
|---|---|
| <img src="screens/arcade_off_full.png" width="400"> | <img src="screens/arcade_on.png" width="400"> |

The new option was tested at 480p with the console set to 4:3. Earlier versions used the same zoom and also worked at 480i over SCART.

## Credits

- Deathsmiles IIX, its artwork and its music © CAVE. This is an unofficial fan patch, not affiliated with CAVE or Microsoft.
- Gallery scans from the official Deathsmiles IIX art book.
- Thanks to the [Xenia](https://github.com/xenia-project/xenia) project, whose work on Xbox 360 file formats made the patcher possible.

How the patch works, for developers: see [TECHNICAL.md](TECHNICAL.md).

## License

The patcher's code is free to use and share under the MIT license (see `LICENSE`), except the parts taken from other projects: `lzx.py` comes from libmspack (LGPL 2.1), `stfs.py` and `xexpatch.py` from Xenia (BSD). Their licenses are in `THIRD_PARTY_LICENSES.txt`. The artwork belongs to CAVE. You need your own copy of the game: the patcher builds the new files from yours, and the download only adds what is new or edited, such as the gallery pictures and four pictures from the arcade version.
