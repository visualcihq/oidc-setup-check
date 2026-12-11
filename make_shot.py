# Writes screenshots/card.png: a synthetic test image whose colour comes from COLOR (default blue).
import os, struct, zlib
c = {"blue": (40, 90, 200), "green": (40, 160, 90)}[os.environ.get("COLOR", "green")]
w, h = 200, 120
raw = b"".join(b"\x00" + bytes(c) * w for _ in range(h))
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
os.makedirs("screenshots", exist_ok=True)
open("screenshots/card.png", "wb").write(png)
