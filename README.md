# Deathsmiles IIX (Xbox 360) – full-screen mode for 4:3 TVs

**You only need this if you play on a 4:3 screen, such as a CRT at 480i. On an HD TV at 720p or 1080p, you don't need it.**

Many of Cave's Xbox 360 games have a "Wide Mode" for people who play on a 4:3 screen or a CRT. Deathsmiles IIX doesn't. Its arcade mode feels like it was added at the last minute: it has no replays, no name entry, no training mode, and no Wide Mode. On a 4:3 screen, the game shows a small widescreen picture with black bars above and below it.

This patch adds that missing mode. Hold BACK while the game starts and the picture fills your 4:3 screen.

## Screenshots

Taken on a real Xbox 360 at 480p 4:3. Normal picture on the left, BACK held at startup on the right.

| | Normal | With the patch |
|---|---|---|
| Title screen | <img src="screens/title_off.png" width="400"> | <img src="screens/title_on.png" width="400"> |
| Deathsmiles IIX / Arrange mode | <img src="screens/iix_off.png" width="400"> | <img src="screens/iix_on.png" width="400"> |
| Arcade mode | <img src="screens/arcade_off_full.png" width="400"> | <img src="screens/arcade_on.png" width="400"> |

## What changes

- **Hold BACK while the game starts** (on any controller) and keep holding it until the title screen. The picture is enlarged to fill the screen, with no black bars. A thin strip is cut off the left and right edges.
- **Start without holding BACK** and the game looks the way it always did. Your choice lasts until you turn the game off.
- **Arcade mode** is a 4:3 game shown inside the widescreen picture, so on a 4:3 TV it is tiny, with black bars all around. With the patch it fills the screen. You can fine-tune it with the game's own screen settings in Arcade mode.

Known issue: while the zoom is on, the Xbox Guide is enlarged too. It still looks fine.

Tested on a real console (RGH, PAL) at 480p over HDMI and at 480i over SCART.

## What you need

- An **RGH/JTAG** Xbox 360 that runs the game from extracted files: a `default.xex` file and a `module` folder.
- **Your own copy of the game.** This download contains no game files. The patcher changes the files you already have.
- The game's title update file, `TU_11LK1UP_0000004000000.0000000000081`. You'll find it on your console in `Content\0000000000000000\435A07D9\000B0000\`.
- A Windows PC with **Python 3** ([python.org](https://www.python.org/downloads/)). When you install it, tick **"Add python.exe to PATH"**.

## How to install

1. **First time only:** open Command Prompt, type `pip install pycryptodome` and press Enter.
2. Download `ds2_wide-1.0.zip` from the [Releases](../../releases) page and unzip it.
3. Copy the game folder from your console to your PC, and put the title update file inside it.
4. Drag the game folder onto **`ds2_wide.bat`**. Wait until it says `Patched ... file(s)`.
5. Copy `default.xex` and the `module` folder back to your console, replacing the old ones.
6. In Aurora or FSD, **turn off the title update** for Deathsmiles IIX. The patched game already includes it.

## If something goes wrong

- If one of your files isn't the version the patcher expects, it changes **nothing** and tells you which file is wrong.
- Running it a second time is safe. It just says "already patched".
- **To undo it:** your original files are kept next to the new ones, ending in `.bak`. Rename them back, then turn the title update on again.

## Credits

- Deathsmiles IIX © CAVE. This is an unofficial fan patch, not connected with CAVE or Microsoft.
- Thanks to the [Xenia](https://github.com/xenia-project/xenia) project, whose work on Xbox 360 file formats made the patcher possible.

How the patch works, for developers: see [TECHNICAL.md](TECHNICAL.md).

## License

The patcher is free to use and share under the MIT license (see `LICENSE`). No game files are included.
