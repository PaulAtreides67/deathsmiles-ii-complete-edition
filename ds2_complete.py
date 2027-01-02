#!/usr/bin/env python3
"""Deathsmiles II Complete Edition: patcher for Deathsmiles IIX (Xbox 360).

  Drop the game folder on the program, or:  python ds2_complete.py <game folder> [<title update file>]

The game folder is only read. The finished files go into a new folder, "COPY TO XBOX", next to the program.
A folder patched by version 1.0 to 2.4 works too: the originals are read from its .bak files.
Running from source needs Python 3.8+ and pycryptodome (see requirements.txt).
"""
import hashlib
import io
import json
import os
import shutil
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from respatch import build_header, build_image, build_res  # noqa: E402
from stfs import Stfs, walk  # noqa: E402
from xexbuild import build_xex  # noqa: E402
from xexpatch import apply_patch  # noqa: E402

PROGRAM_DIR = os.path.dirname(os.path.abspath(sys.executable)) if getattr(sys, "frozen", False) else HERE
OUT_NAME = "COPY TO XBOX"
TU_NAME = "TU_11LK1UP_0000004000000.0000000000081"
MAPS_NOTE = "mini01_res/res/minigame/README.txt"     # the level editor of Tsukaima Race saves into this folder
MAPS_TEXT = (b"Tsukaima Race: DATA SAVE in the level editor writes its maps here (mini_mapdata_1.dat .. mini_mapdata_30.dat).\n"
             b"Delete a map to get the original stage back in the editor.\n")


class Problem(Exception):
    """Something the player can fix; the text is shown as it is."""


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def read(path):
    try:
        with open(path, "rb") as f:
            return f.read()
    except PermissionError:
        raise Problem("Windows did not allow reading this file:\n  %s\n"
                      "Close any program that is using it and try again." % path)


def local(folder, key):
    return os.path.join(folder, *key.split("/"))


def is_game(folder):
    return os.path.isfile(os.path.join(folder, "default.xex")) and os.path.isdir(os.path.join(folder, "module"))


def find_game(arg):
    if arg:
        p = os.path.abspath(arg.strip().strip('"'))
        if os.path.isfile(p):
            p = os.path.dirname(p)
        if is_game(p):
            return p
        # one folder too high?
        if os.path.isdir(p):
            inner = [os.path.join(p, n) for n in os.listdir(p) if n != OUT_NAME and is_game(os.path.join(p, n))]
            if len(inner) == 1:
                return inner[0]
        raise Problem("This is not the game folder:\n  %s\n"
                      "The right folder has default.xex, a module folder and a res folder in it." % p)
    if is_game(PROGRAM_DIR):
        return PROGRAM_DIR
    return find_game(input("Drag the game folder into this window and press Enter: ") or ".")


def find_title_update(game, arg, want):
    if arg:
        paths = [os.path.abspath(arg)]
        if not os.path.isfile(paths[0]):
            raise Problem("There is no title update file at:\n  %s" % paths[0])
    else:
        paths = [os.path.join(PROGRAM_DIR, n) for n in os.listdir(PROGRAM_DIR)]
        for folder, _dirs, names in os.walk(game):
            paths += [os.path.join(folder, n) for n in names]
        paths = [p for p in paths if os.path.basename(p).upper().startswith("TU_")]
    for p in paths:
        if os.path.isfile(p) and sha1(read(p)) == want:
            return p
    raise Problem(("The title update file is not the right one or is damaged.\n" if paths else
                   "The title update file is missing.\n")
                  + "Copy this file from your console into the game folder and try again:\n  %s\n"
                    "It is in Content\\0000000000000000\\435A07D9\\000B0000\\ on the console." % TU_NAME)


def read_title_update(path, patch):
    package = Stfs(path)
    entries = {e.path().replace("\\", "/"): e for e in walk(package.read_tree()) if not e.is_dir}
    out = {info["patch"]: package.read_file(entries[info["patch"]], verify=True) for info in patch["files"].values()}
    good, total = package.hash_checks
    if not total or good != total:
        raise RuntimeError("title update block check failed")     # its SHA-1 was right, so the file is good
    return out


def not_original(key):
    return Problem("%s is not the original file from the game disc.\n"
                   "Copy the game from your disc again (or from an unpatched backup) and try once more." % key.replace("/", "\\"))


def original_program(game, key, info, update):
    """The title-updated header and image of one program file, made from the file or from the .bak an older version left."""
    path = local(game, key)
    found = [p for p in (path, path + ".bak") if os.path.isfile(p)]
    if not found:
        raise Problem("%s is missing in the game folder." % key.replace("/", "\\"))
    for p in found:
        data = read(p)
        if sha1(data) == info["out_sha1"] or sha1(data) in info["old_out_sha1"]:
            continue
        try:
            header, image, state = apply_patch(data, update)
        except Exception:
            continue
        if state.get("signature_digest_match") and len(image) == info["tu_image_size"] and sha1(image) == info["tu_image_sha1"]:
            return header, bytes(image)
    raise not_original(key)


class Disc:
    """The game's own res files, checked before use. Only the last few stay in memory."""

    def __init__(self, game, sources):
        self.game, self.sources, self.held = game, sources, {}

    def __call__(self, key):
        if key not in self.held:
            path = local(self.game, key)
            found = [p for p in (path, path + ".bak") if os.path.isfile(p)]
            if not found:
                raise Problem("%s is missing in the game folder." % key.replace("/", "\\"))
            for p in found:
                data = read(p)
                if sha1(data) == self.sources[key]:
                    break
            else:
                raise not_original(key)
            while len(self.held) >= 4:
                self.held.pop(next(iter(self.held)))
            self.held[key] = data
        return self.held[key]


def run(args):
    patch = json.loads(read(os.path.join(HERE, "ds2_patch.json")))
    print("%s %s\n" % (patch["name"], patch["version"]))
    data = os.path.join(HERE, "ds2_data.bin")
    if not os.path.isfile(data):
        raise Problem("ds2_data.bin is missing. Take it from the source zip on the Releases page and put it next to "
                      "ds2_complete.py.")
    game = find_game(args[0] if args else None)
    print("Game folder: %s" % game)
    out = os.path.join(PROGRAM_DIR, OUT_NAME)
    if os.path.normcase(os.path.realpath(out)) == os.path.normcase(os.path.realpath(game)):
        raise Problem("That is the finished folder. Use the original game folder instead.")
    title_update = find_title_update(game, args[1] if len(args) > 1 else None, patch["tu_sha1"])

    with zipfile.ZipFile(io.BytesIO(read(data))) as z:
        res = json.loads(z.read("files.json"))
        new = z.read("new.bin")
    size = sum(v["size"] for v in list(patch["files"].values()) + list(res["files"].values()))
    if shutil.disk_usage(PROGRAM_DIR).free < size + (50 << 20):
        raise Problem("Not enough free space next to the patcher. It needs about %d MB." % ((size >> 20) + 50))

    steps = len(patch["files"]) + len(res["files"])
    pending = []

    def keep(key, content):
        path = local(out, key)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        pending.append(path)
        with open(path + ".tmp", "wb") as f:
            f.write(content)

    def step(n):
        print("\rWorking: file %d of %d " % (n, steps), end="", flush=True)

    try:
        updates = read_title_update(title_update, patch)
        images = {}
        n = 0
        for key, info in patch["files"].items():
            n += 1
            step(n)
            header, images[key] = original_program(game, key, info, updates[info["patch"]])
            done = build_xex(build_header(header, info), build_image(images[key], info, images))
            if sha1(done) != info["out_sha1"]:
                raise RuntimeError("check failed: " + key)
            keep(key, done)
        images.clear()
        disc = Disc(game, res["sources"])
        for key, info in res["files"].items():
            n += 1
            step(n)
            done = build_res(info, disc, new)
            if sha1(done) != info["sha1"]:
                raise RuntimeError("check failed: " + key)
            keep(key, done)
        keep(MAPS_NOTE, MAPS_TEXT)
        try:
            for path in pending:
                try:
                    os.replace(path + ".tmp", path)
                except OSError:
                    raise Problem("This file could not be replaced:\n  %s\n"
                                  "The %s folder is not complete now, so don't copy it to your console.\n"
                                  "Close any program that is using the file, delete that folder and run the patcher again." % (path, OUT_NAME))
        except KeyboardInterrupt:
            raise Problem("Stopped while the files were being replaced. The %s folder is not complete now, so don't copy it to "
                          "your console.\nDelete that folder and run the patcher again." % OUT_NAME)
    except BaseException:
        print()
        for path in pending:
            if os.path.exists(path + ".tmp"):
                os.remove(path + ".tmp")
        for folder, _dirs, _names in os.walk(out, topdown=False):     # no empty folder after an error
            if not os.listdir(folder):
                os.rmdir(folder)
        raise

    print("\n\nDone! Your game folder was not changed.\n")
    print("1. Copy everything inside this folder over the game on your console and replace the old files:")
    print("     %s" % out)
    print("2. Turn off the Deathsmiles IIX title update in Aurora or FSD. The new files already include it.")


def main(argv):
    code = 0
    try:
        run(argv[1:])
    except Problem as e:
        print("\n%s" % e)
        code = 1
    except (KeyboardInterrupt, EOFError):
        print("\nStopped.")
        code = 1
    except PermissionError as e:
        print("\nWindows did not allow writing here:\n  %s\nMove the patcher to another folder, for example the desktop, "
              "and try again." % (e.filename or PROGRAM_DIR))
        code = 1
    except Exception as e:
        print("\nSomething went wrong: %s: %s\nPlease report this on the GitHub page." % (type(e).__name__, e))
        code = 1
    if sys.stdin is not None and sys.stdin.isatty():
        try:
            input("\nPress Enter to close this window.")
        except (KeyboardInterrupt, EOFError):
            pass
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv))
