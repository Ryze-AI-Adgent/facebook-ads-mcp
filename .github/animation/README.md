# Animation tools

Source of `assets/features/skill-and-ryze.gif`: the page `assets/features/skill-and-ryze.html`, which draws the frame for the time given as `#t=<seconds>`. `render.py` screenshots it with headless Chrome at 10 frames per second and builds the GIF with Pillow (identical frames at the end are dropped, the last frame is held 3 seconds). Maintainers only.

```bash
CHROME="/path/to/chrome" python .github/animation/render.py assets/features/skill-and-ryze.html assets/features/skill-and-ryze.gif 11.5
```

The numbers in the animation come from the recorded run of `facebook-ads-budget-pacing` on the sample data (`examples/real-run-budget-pacing.md`).
