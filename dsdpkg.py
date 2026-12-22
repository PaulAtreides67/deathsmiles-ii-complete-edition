"""Deathsmiles IIX resource packages (res/DSDnnn.bin): list the files inside and unpack them.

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


def unpack(d):
    """A packed file: {size, tokens, start of the data}, flag bits from 0x0c (0 = one byte, 1 = {offset : 11, length - 3 : 5})."""
    total, tokens, p = struct.unpack_from(">3I", d)
    out = bytearray()
    for k in range(tokens):
        if not d[12 + (k >> 3)] >> (7 - (k & 7)) & 1:
            out.append(d[p])
            p += 1
            continue
        v = d[p] << 8 | d[p + 1]
        p += 2
        off, n = v >> 5, (v & 31) + 3
        if not 0 < off <= len(out):
            raise ValueError("damaged packed file")
        if off >= n:
            out += out[-off:len(out) - off + n]
        else:
            out += (out[-off:] * (n // off + 1))[:n]
    if len(out) != total or p != len(d):
        raise ValueError("damaged packed file")
    return bytes(out)
