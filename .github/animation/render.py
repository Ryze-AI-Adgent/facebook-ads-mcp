"""Render an animation HTML page (it reads #t=<seconds>) to a GIF, 10 frames per second.

Usage: python render.py page.html out.gif SECONDS
Needs Pillow and Chrome or Chromium (set CHROME to its path; default "chromium").
Frames go to a temporary folder next to out.gif and are removed at the end.
"""
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops

html, out, secs = sys.argv[1], sys.argv[2], float(sys.argv[3])
output = Path(out).resolve()
url = Path(html).resolve().as_uri()
chrome = os.environ.get("CHROME", "chromium")
ims = []
with TemporaryDirectory(prefix="animation-", dir=output.parent) as tmp:
    for k in range(int(secs * 10) + 1):
        shot = Path(tmp) / "frame.png"
        result = subprocess.run(
            [
                chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--no-first-run", "--disable-background-networking", "--allow-file-access-from-files",
                f"--user-data-dir={Path(tmp) / 'chrome'}", "--force-device-scale-factor=1",
                "--window-size=1280,640", f"--screenshot={shot}", f"{url}#t={k / 10:.1f}",
            ],
            capture_output=True, text=True, errors="replace", timeout=30,
        )
        if result.returncode or not shot.is_file():
            sys.exit(f"Frame {k} was not written: {result.stderr.strip()[:300]}")
        with Image.open(shot) as frame:
            ims.append(frame.convert("RGB"))
        shot.unlink()
last = len(ims) - 1
while last > 0 and ImageChops.difference(ims[last], ims[last - 1]).getbbox() is None:
    last -= 1
ims = ims[:last + 1]
pal = ims[-1].quantize(colors=255, method=Image.MEDIANCUT, dither=Image.Dither.NONE)
q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in ims]
d = [100] * len(q)
d[-1] = 3000
q[0].save(output, save_all=True, append_images=q[1:], duration=d, loop=0, optimize=True)
print(out, len(q), "frames", output.stat().st_size, "bytes")
