"""Puts the patched files together from the player's own files and the patch data."""
from dsdpkg import unpack


def swap_pairs(b):
    out = bytearray(len(b) // 2 * 2)
    out[0::2] = b[1::2]
    out[1::2] = b[0:len(out):2]
    return bytes(out)


def _apply(buf, runs):
    for off, new in runs:
        new = bytes.fromhex(new)
        if off + len(new) > len(buf):
            raise ValueError("patch data out of range")
        buf[off:off + len(new)] = new


def build_image(image, info, images):
    """Program image: the title-updated image, made longer if needed, pieces of the other program files, then the changed bytes.

    images holds this file and those built before it, so ds2_patch.json must list a file after every file it copies from."""
    out = bytearray(image) + bytes(info["size"] - len(image))
    for at, name, src, n in info["copies"]:
        out[at:at + n] = images[name][src:src + n]
    _apply(out, info["runs"])
    if len(out) != info["size"]:
        raise ValueError("wrong image size")
    return bytes(out)


def build_header(header, info):
    out = bytearray(header)
    _apply(out, info["header"])
    return bytes(out)


def build_res(info, get, new):
    """One res file. Pieces: n = new data, f = part of a game file, p = part of a picture inside a game file.
    get(name) returns the bytes of a game file, new holds the new data."""
    out = []
    pics = {}
    for op in info["ops"]:
        if op[0] == "n":
            _, off, n = op
            piece = new[off:off + n]
        elif op[0] == "f":
            _, name, off, n = op
            piece = get(name)[off:off + n]
        else:
            _, name, at, packed, swap, off, n = op
            key = (name, at, packed, swap)
            if key not in pics:
                d = get(name)
                d = unpack(d[at:at + packed]) if packed else d[at:]
                pics[key] = swap_pairs(d) if swap else d
            piece = pics[key][off:off + n]
        if len(piece) != n:
            raise ValueError("a source file is too short")
        out.append(piece)
    return b"".join(out)
