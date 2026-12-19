"""Deathsmiles IIX resource packages (res/DSDnnn.bin): read one, and build the Arcade packages with arrange music.

Layout (big-endian): 0x10 header {c0090117, file size, data start, entry count}, then 0x114-byte entries from 0x10:
+0x14 index / packed flag, +0x18 size, +0x1c packed size (0 = stored raw), +0x20 offset, +0x24 file name.
The file data follows without gaps.
"""
import struct

MAGIC = 0xC0090117
FIRST, ENT = 0x10, 0x114


def read_pkg(d):
    """-> (header bytes, bytes between the entries and the data, [[entry, data], ...])"""
    if len(d) < FIRST:
        raise ValueError("not a resource package")
    magic, size, start, n = struct.unpack_from(">4I", d)
    if magic != MAGIC or size != len(d) or start != 0x24 + ENT * n or start > size:
        raise ValueError("not a resource package")
    entries = []
    pos = start
    for k in range(n):
        h = bytearray(d[FIRST + ENT * k:FIRST + ENT * (k + 1)])
        _, sz, packed, off = struct.unpack_from(">4I", h, 0x14)
        if off != pos:
            raise ValueError("unexpected package layout (entry %d)" % k)
        pos = off + (packed or sz)
        entries.append([h, d[off:pos]])
    if pos != size:
        raise ValueError("unexpected package layout (size)")
    return d[:FIRST], d[FIRST + ENT * n:start], entries


def name_of(entry):
    path = bytes(entry[0][0x24:]).split(b"\0")[0].decode("latin1")
    return path.replace("\\", "/").split("/")[-1].lower()


def write_pkg(head, gap, entries):
    start = 0x24 + ENT * len(entries)
    pos = start
    for k, e in enumerate(entries):
        e[0][0x14] = k
        struct.pack_into(">I", e[0], 0x20, pos)
        pos += len(e[1])
    out = [head[:4], struct.pack(">3I", pos, start, len(entries))]
    out += [bytes(e[0]) for e in entries]
    out.append(gap)
    out += [e[1] for e in entries]
    return b"".join(out)


def build_pkg(base, donor, swap, extra=None):
    """Package base with the files named in swap {base name: donor name} taken from package donor
    (the entries keep their own names), then all files of package extra added at the end."""
    head, gap, entries = read_pkg(base)
    new = {name_of(e): e for e in read_pkg(donor)[2]}
    done = 0
    for e in entries:
        src = new.get(swap.get(name_of(e)))
        if src is not None:
            e[1] = src[1]
            e[0][0x16] = src[0][0x16]               # packed flag
            e[0][0x18:0x20] = src[0][0x18:0x20]     # size, packed size
            done += 1
    if done != len(swap):
        raise ValueError("music files not found in the package")
    if extra is not None:
        entries += read_pkg(extra)[2]
    return write_pkg(head, gap, entries)
