#!/usr/bin/env python3
import os, struct, zlib, math

os.makedirs('icons', exist_ok=True)

def make_icon(size, path):
    # Draw a blue square with "SAU" text as PNG
    img = []
    for y in range(size):
        row = []
        for x in range(size):
            r = int(x / size * 255)
            # Blue gradient background
            bg_r, bg_g, bg_b = 26, 106, 191
            # Rounded corners mask
            cx, cy = size/2, size/2
            radius = size * 0.15
            # Simple flat blue
            row.extend([bg_r, bg_g, bg_b, 255])
        img.append(bytes(row))

    def png_chunk(chunk_type, data):
        c = chunk_type + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

    raw = b''
    for row in img:
        raw += b'\x00' + row

    compressed = zlib.compress(raw, 9)

    png = b'\x89PNG\r\n\x1a\n'
    png += png_chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0))
    png += png_chunk(b'IDAT', compressed)
    png += png_chunk(b'IEND', b'')

    with open(path, 'wb') as f:
        f.write(png)

make_icon(192, 'icons/icon-192.png')
make_icon(512, 'icons/icon-512.png')
print("Icons generated")
