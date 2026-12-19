#!/usr/bin/env python3
"""
Deathsmiles IIX (Xbox 360) quality-of-life patcher (Arcade training + replays,
boss start in training, arrange music, auto-fire fix, 4:3 full-screen mode).
Also upgrades a folder patched by 1.0, 2.0, 2.1 or 2.2.

Usage:
  python ds2_qol.py <game folder> [<TU file>]

The game folder must hold default.xex, a module folder with the 4 module DLLs and
the res folder (its arrange music is copied into 4 new files for Arcade mode).
The TU file is TU_11LK1UP_0000004000000.0000000000081 (title update 1.0.1.0).
If the TU file is not given, the patcher looks in the game folder, then next to
this script, for a file whose name starts with TU_ and begins with magic LIVE.

Requires: Python 3.8+, pycryptodome (see requirements.txt).
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from dsdpkg import build_pkg  # noqa: E402
from stfs import Stfs, walk  # noqa: E402
from xexbuild import build_xex  # noqa: E402
from xexpatch import apply_patch  # noqa: E402

PATCH_JSON = os.path.join(HERE, "ds2_qol.json")
TU_MAGIC = b"LIVE"
TU_NAME_HINT = "TU_11LK1UP_0000004000000.0000000000081"


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def load_patch():
    with open(PATCH_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def pause_if_bat(started_without_args):
    # .bat sets DS2_QOL_BAT=1 and pauses itself; avoid a double pause.
    if os.environ.get("DS2_QOL_BAT") == "1":
        return
    if not started_without_args:
        return
    if not sys.stdin.isatty():
        return
    try:
        input("Press Enter to exit...")
    except Exception:
        pass


def usage():
    print("Usage: python ds2_qol.py <game folder> [<TU file>]")
    print("  <game folder>: folder holding default.xex, module\\ and res\\")
    print("  <TU file>: optional path to %s" % TU_NAME_HINT)


def resolve_game_dir(arg):
    p = os.path.abspath(arg)
    if os.path.isfile(p) and os.path.basename(p).lower() == "default.xex":
        p = os.path.dirname(p)
    return p


def is_tu_candidate(path):
    name = os.path.basename(path)
    if not name.upper().startswith("TU_"):
        return False
    try:
        with open(path, "rb") as f:
            magic = f.read(4)
    except Exception:
        return False
    return magic == TU_MAGIC


def find_tu_file(game_dir, tu_arg):
    if tu_arg:
        p = os.path.abspath(tu_arg)
        if not os.path.isfile(p):
            raise FileNotFoundError("TU file not found: %s" % p)
        return p

    candidates = []
    for base in [game_dir, HERE]:
        try:
            names = os.listdir(base)
        except Exception:
            continue
        for name in names:
            p = os.path.join(base, name)
            if os.path.isfile(p) and is_tu_candidate(p):
                candidates.append(os.path.abspath(p))
    # de-dupe while preserving order
    seen = set()
    uniq = []
    for c in candidates:
        k = os.path.normcase(c)
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    if len(uniq) == 1:
        return uniq[0]
    if len(uniq) == 0:
        print("Could not find the title update TU file.")
    else:
        print("Found more than one TU file:")
        for c in uniq:
            print("  %s" % c)
    p = input("Path to %s: " % TU_NAME_HINT).strip()
    if (p.startswith('"') and p.endswith('"')) or (p.startswith("'") and p.endswith("'")):
        p = p[1:-1]
    p = os.path.abspath(p)
    if not os.path.isfile(p):
        raise FileNotFoundError("TU file not found: %s" % p)
    return p


def read_patch_files_from_tu(tu_path, patch):
    # Read the 5 patch files from the STFS package. Require all level-0 hash checks to match.
    s = Stfs(tu_path)
    tree = s.read_tree()
    entries = {}
    for e in walk(tree):
        if not e.is_dir:
            entries[e.path().replace("\\", "/")] = e

    wanted = []
    for name, info in patch["files"].items():
        wanted.append(info["patch"])

    patches = {}
    for p in wanted:
        e = entries.get(p)
        if e is None:
            raise ValueError("TU package is missing patch file: %s" % p)
        patches[p] = s.read_file(e, verify=True)

    ok, total = s.hash_checks
    if total <= 0 or ok != total:
        raise ValueError(
            "TU package hash check failed: %d/%d level-0 hash checks matched" % (ok, total)
        )
    return patches


def file_path(game_dir, key):
    # key uses forward slashes in JSON
    return os.path.join(game_dir, *key.split("/"))


def decide_file(key, info, game_dir, patch_bytes):
    path = file_path(game_dir, key)
    if not os.path.exists(path):
        return {"status": "ERROR", "key": key, "path": path,
                "reason": "missing file: %s" % path}

    data = None
    with open(path, "rb") as f:
        data = f.read()
    file_sha1 = sha1(data)
    if file_sha1 == info["out_sha1"]:
        return {"status": "PATCHED", "key": key, "path": path, "data": data}

    bak = path + ".bak"
    bak_note = ""
    if os.path.exists(bak):
        bak_note = " If a %s.bak exists, the .bak may be the original." % os.path.basename(path)

    if file_sha1 in info.get("old_out_sha1", []):
        # An older version of this patch: rebuild from the original kept in the .bak.
        if not os.path.exists(bak):
            return {"status": "ERROR", "key": key, "path": path,
                    "reason": ("%s: patched by an older version of this patch, and the original "
                               "%s.bak is missing. Put the original file back first."
                               % (key, os.path.basename(path)))}
        with open(bak, "rb") as f:
            data = f.read()
        bak_note = " (read from %s.bak, left from the older patch)" % os.path.basename(path)

    try:
        hdr, image, pinfo = apply_patch(data, patch_bytes)
    except Exception as e:
        return {
            "status": "ERROR",
            "key": key,
            "path": path,
            "reason": (
                "%s: not the retail 1.0.0.0 copy this patch expects (%s).%s"
                % (key, e, bak_note)
            ),
        }

    if not pinfo.get("signature_digest_match"):
        return {
            "status": "ERROR",
            "key": key,
            "path": path,
            "reason": (
                "%s: not the retail 1.0.0.0 copy this patch expects (signature digest mismatch).%s"
                % (key, bak_note)
            ),
        }

    img_sha1 = sha1(image)
    if img_sha1 != info["tu_image_sha1"] or len(image) != info["tu_image_size"]:
        return {
            "status": "ERROR",
            "key": key,
            "path": path,
            "reason": (
                "%s: TU image does not match the expected title update image "
                "(got sha1=%s size=%d, expected sha1=%s size=%d).%s"
                % (key, img_sha1, len(image), info["tu_image_sha1"], info["tu_image_size"], bak_note)
            ),
        }

    patched = bytearray(image)
    for r in info["runs"]:
        off = r["off"]
        ln = r["len"]
        orig = bytes(patched[off:off + ln])
        if sha1(orig) != r["orig_sha1"]:
            return {
                "status": "ERROR",
                "key": key,
                "path": path,
                "reason": (
                    "%s: unexpected bytes at image offset 0x%X (run orig_sha1 mismatch).%s"
                    % (key, off, bak_note)
                ),
            }
        patched[off:off + ln] = bytes.fromhex(r["new"])

    out = build_xex(hdr, bytes(patched))
    out_sha1 = sha1(out)
    if out_sha1 != info["out_sha1"]:
        return {
            "status": "ERROR",
            "key": key,
            "path": path,
            "reason": (
                "%s: built output sha1 mismatch (got %s, expected %s)"
                % (key, out_sha1, info["out_sha1"])
            ),
        }

    # Release the input image promptly; keep only built output and original bytes for backup/write.
    del patched
    del image
    return {"status": "CLEAN", "key": key, "path": path, "data": data, "out": out}


def decide_res(key, info, game_dir):
    """One of the new res files: an Arcade package with its music replaced by the game's arrange music."""
    path = file_path(game_dir, key)
    if os.path.isfile(path):
        with open(path, "rb") as f:
            if sha1(f.read()) == info["out_sha1"]:
                return {"status": "PATCHED", "key": key, "path": path}

    src = {}
    for part in ("base", "donor", "extra"):
        if part not in info:
            continue
        name = info[part]["file"]
        p = file_path(game_dir, name)
        if not os.path.isfile(p):
            return {"status": "ERROR", "key": key, "path": path,
                    "reason": "missing file: %s (the patch needs the game's whole res folder)" % p}
        with open(p, "rb") as f:
            src[part] = f.read()
        if sha1(src[part]) != info[part]["sha1"]:
            return {"status": "ERROR", "key": key, "path": path,
                    "reason": "%s: not the original file of the game (changed or damaged copy)" % name}

    out = build_pkg(src["base"], src["donor"], info["swap"], src.get("extra"))
    if sha1(out) != info["out_sha1"]:
        return {"status": "ERROR", "key": key, "path": path,
                "reason": "%s: built output sha1 mismatch (got %s, expected %s)"
                          % (key, sha1(out), info["out_sha1"])}
    return {"status": "CLEAN", "key": key, "path": path, "out": out, "new_file": True}


def main(argv):
    started_without_args = len(argv) < 2
    try:
        if len(argv) < 2:
            usage()
            return 2
        game_dir = resolve_game_dir(argv[1])
        tu_arg = argv[2] if len(argv) >= 3 else None
        if not os.path.isdir(game_dir):
            print("Error: not a folder: %s" % game_dir)
            return 1

        patch = load_patch()

        # Step 1: TU SHA-1 must match.
        tu_path = find_tu_file(game_dir, tu_arg)
        tu_data = None
        with open(tu_path, "rb") as f:
            tu_data = f.read()
        tu_actual = sha1(tu_data)
        if tu_actual != patch["tu_sha1"]:
            print(
                "Error: not the expected title update TU_11LK1UP..., version 1.0.1.0 "
                "(got sha1 %s, expected %s): %s"
                % (tu_actual, patch["tu_sha1"], tu_path)
            )
            return 1
        # keep tu_data out of memory pressure? it's ~0.8MB, fine; but we only need it for sha1.
        del tu_data

        # Step 2: read 5 patch files from TU STFS, verify level-0 hash checks.
        try:
            patch_files = read_patch_files_from_tu(tu_path, patch)
        except Exception as e:
            print("Error: failed to read TU package: %s" % e)
            return 1

        # Step 3: per file, all checks before any write. Process files one at a time.
        decisions = []
        for key in patch["files"].keys():
            info = patch["files"][key]
            pbytes = patch_files[info["patch"]]
            try:
                dec = decide_file(key, info, game_dir, pbytes)
            except Exception as e:
                dec = {"status": "ERROR", "key": key, "path": file_path(game_dir, key),
                       "reason": "%s: %s" % (key, e)}
            decisions.append(dec)
            # drop patch bytes reference not needed? keep for simplicity; small.

        for key, info in patch["res"].items():
            try:
                dec = decide_res(key, info, game_dir)
            except Exception as e:
                dec = {"status": "ERROR", "key": key, "path": file_path(game_dir, key),
                       "reason": "%s: %s" % (key, e)}
            decisions.append(dec)

        errors = [d for d in decisions if d["status"] == "ERROR"]
        if errors:
            for d in errors:
                print("Error: %s" % d["reason"])
            print("Nothing changed.")
            return 1

        all_patched = all(d["status"] == "PATCHED" for d in decisions)
        if all_patched:
            print("All files are already patched.")
            return 0

        # Step 5: write. Never delete the current file before the new one is safely on disk.
        # The new res files go first: the patched game needs them.
        written = []
        for d in sorted(decisions, key=lambda d: not d["key"].startswith("res/")):
            if d["status"] != "CLEAN":
                print("%s: already patched" % d["key"])
                continue
            path = d["path"]
            bak = path + ".bak"
            tmp = path + ".tmp"
            with open(tmp, "wb") as f:
                f.write(d["out"])
            if not d.get("new_file") and not os.path.exists(bak):
                os.replace(path, bak)
            os.replace(tmp, path)
            written.append(d["key"])
            print("%s: %s" % (d["key"], "created" if d.get("new_file") else "patched"))

        print("")
        print("Patched %d file(s)." % len(written))
        print("Next steps on the console:")
        print("  1. Copy default.xex, the module folder and the new res files (%s)"
              % ", ".join(os.path.basename(k) for k in patch["res"]))
        print("     back to the game folder on the console.")
        print("  2. Disable the Deathsmiles IIX title update in Aurora/FSD, because it is now built in.")
        print("  3. Arcade mode now has TRAINING MENU and REPLAY in its menu.")
        print("     In the training menu of every mode, set BOSS to Boss to start at the boss")
        print("     (Arcade: Fields A to D, Deathsmiles IIX and Arrange mode: Fields A to F).")
        print("  4. Arrange music: Arcade menu -> OPTION -> GAME SETTING -> ARRANGE MUSIC (needs the DLC).")
        print("  5. For a 4:3 TV: hold BACK on any controller while the game boots (until the title screen).")
        return 0

    except KeyboardInterrupt:
        print("\nCancelled.")
        return 1
    except Exception as e:
        print("Error: %s" % e)
        return 1
    finally:
        pause_if_bat(started_without_args)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
