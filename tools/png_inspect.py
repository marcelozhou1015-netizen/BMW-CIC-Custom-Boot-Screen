"""Read-only PNG structural inspector (Python 3 standard library)."""
import argparse
import hashlib
import struct
import zlib
from pathlib import Path

def inspect(path):
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Not a PNG")
    pos = 8
    count = 0
    dims = None
    end = False
    while pos + 12 <= len(data):
        size = struct.unpack_from(">I", data, pos)[0]
        if size > len(data) - pos - 12:
            raise ValueError("Truncated chunk")
        kind = data[pos+4:pos+8]
        payload = data[pos+8:pos+8+size]
        crc = struct.unpack_from(">I", data, pos+8+size)[0]
        if zlib.crc32(kind + payload) & 0xffffffff != crc:
            raise ValueError("CRC mismatch: " + repr(kind))
        if count == 0:
            if kind != b"IHDR" or size != 13:
                raise ValueError("Missing valid IHDR")
            dims = struct.unpack(">IIBBBBB", payload)
        count += 1
        pos += size + 12
        if kind == b"IEND":
            if size != 0 or pos != len(data):
                raise ValueError("Invalid IEND or trailing bytes")
            end = True
            break
    if not end or dims is None:
        raise ValueError("Incomplete PNG")
    print("width=%d height=%d depth=%d color_type=%d" % dims[:4])
    print("chunks=%d bytes=%d sha256=%s" % (count,len(data),hashlib.sha256(data).hexdigest()))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("png")
    inspect(parser.parse_args().png)
