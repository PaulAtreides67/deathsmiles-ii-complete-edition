# Technical notes

For players, everything you need is in the [README](README.md).

## How it works

The game's statically linked D3D scaler-parameter function (title update address `0x82191E40`, 2 callers) gets wrapped by a small PowerPC cave at `0x825386C0`. When BACK was held at boot, the cave crops the scaler's source rectangle by 1/8 on every side. The cave checks pads 1-4 through the game's `XInputGetState`. The game itself draws nothing different.

Title update 1.0.1.0 is built in. The patcher applies the title update to `default.xex` and the 4 module DLLs, so the title update must be disabled on the console afterwards.

The patcher output is byte-identical to the build tested on hardware.

## Command line

`python ds2_wide.py "path\to\game folder" ["path\to\TU file"]`. Without the second argument, the patcher looks for the TU file in the game folder and next to the patcher.

The patcher checks the TU file and all 5 game files (`default.xex` + 4 module DLLs) by hash before writing anything, keeps a `*.bak` of every original (never overwriting an existing backup), and writes the patched `.xex` files unencrypted and uncompressed (larger files, normal for RGH/JTAG).

## Files

| File | Purpose |
|---|---|
| `ds2_wide.py` | the patcher |
| `ds2_wide.bat` | drag-and-drop launcher for Windows |
| `ds2_wide.json` | patch data: TU hash, per-file hashes, and image patch runs |
| `stfs.py`, `lzx.py`, `xexcommon.py`, `xexpatch.py`, `xexbuild.py`, `xexverify.py` | STFS, LZX, and XEX2 format support |

## Credits

XEX2, STFS, and LZX format details from the [xenia](https://github.com/xenia-project/xenia) project (ported, not run). The rebuilt `.xex` layout follows xsdk's `elf2xex`.
