#!/usr/bin/env python3
"""Caught Red-Pawed: verify entry.png and copy it to the output directory."""

import binascii
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB
EXPECTED_SIZE = (1024, 1024)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    if not os.path.isfile(source):
        return fail(f"entry.png not found next to main.py ({source})")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail(f"entry.png is {size} bytes, over the 1 MiB limit")

    with open(source, "rb") as fh:
        data = fh.read()

    if not data.startswith(PNG_MAGIC):
        return fail("entry.png does not start with the PNG magic bytes")

    # IHDR is the first chunk: 8 magic + 4 length + 4 type, then width/height.
    if len(data) < 24 or data[12:16] != b"IHDR":
        return fail("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        return fail(f"entry.png is {width}x{height}, expected 1024x1024")

    # IHDR CRC covers the chunk type plus its 13 data bytes.
    ihdr_crc_stored = struct.unpack(">I", data[29:33])[0]
    ihdr_crc_actual = binascii.crc32(data[12:29]) & 0xFFFFFFFF
    if ihdr_crc_stored != ihdr_crc_actual:
        return fail("entry.png IHDR chunk fails its CRC check (corrupt?)")

    # Walk every chunk, verifying each chunk's CRC; the file must contain
    # image data (IDAT) and end exactly with a well-formed IEND.
    offset = len(PNG_MAGIC)
    saw_iend = False
    saw_idat = False
    while offset + 8 <= len(data):
        (chunk_len,) = struct.unpack(">I", data[offset : offset + 4])
        chunk_type = data[offset + 4 : offset + 8]
        chunk_end = offset + 12 + chunk_len
        if chunk_end > len(data):
            return fail(
                f"entry.png chunk {chunk_type.decode('ascii', 'replace')} "
                f"at byte {offset} overruns the file "
                f"(needs {chunk_end} bytes, file has {len(data)})"
            )
        crc_stored = struct.unpack(">I", data[chunk_end - 4 : chunk_end])[0]
        crc_actual = binascii.crc32(data[offset + 4 : chunk_end - 4]) & 0xFFFFFFFF
        if crc_stored != crc_actual:
            return fail(
                f"entry.png chunk {chunk_type.decode('ascii', 'replace')} "
                f"at byte {offset} fails its CRC check (corrupt?)"
            )
        if chunk_type == b"IDAT":
            saw_idat = True
        if chunk_type == b"IEND":
            saw_iend = chunk_end == len(data)
            break
        offset = chunk_end
    if not saw_idat:
        return fail("entry.png has no IDAT chunk (no image data)")
    if not saw_iend:
        return fail("entry.png does not end with a well-formed IEND chunk")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)

    print(f"ok: entry.png {width}x{height}, {size} bytes -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
