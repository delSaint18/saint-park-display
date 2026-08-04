# SAINT PARK DISPLAY

> I wrote a Python program that draws my typeface, and it's the display face across everything I make.

SAINT PARK DISPLAY is a heavy condensed display face in two weights, built for wordmarks and big headings. It is not drawn in a font editor. Every glyph is authored in code as overlapping positive and negative shapes, then unioned and subtracted with Skia pathops and compiled with fontTools. The program is the source of truth; the TTFs are its output.

**[See the specimen →](https://delsaint18.github.io/saint-park-display/)**

## Where it lives

The display face across the whole Saint Park family: [RampArt Studio](https://delsaint18.github.io/rampart-studio/), the [Saint Park gallery](https://delsaint18.github.io/), the Studio desktop app, and the tools in between.

## Files

| File | What it is |
| --- | --- |
| `SaintParkDisplay-Heavy.ttf` | The heavy weight. The wordmark face. |
| `SaintParkDisplay-Regular.ttf` | The regular weight. |
| `saintpark_font_generator.py` | The program that draws the typeface. |
| `proof-sheet-*.png` | Iteration proofs, v3 to v5. The face earned its shapes. |

## Build it yourself

```bash
pip install fonttools skia-pathops
python3 saintpark_font_generator.py
```

## License

SIL Open Font License 1.1. See `OFL.txt`. Use it, embed it, ship it; keep the license with it.

---

SAINTPARK · a delSaint practice · every piece is a song
