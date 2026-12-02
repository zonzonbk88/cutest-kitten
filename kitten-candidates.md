# Cutest Kitten Picture Showdown — candidates log

Competition: u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115
Built: 2026-12-02 ~21:12–21:20 +07, in-session after the 14:00Z opening.
Gate (from RULES.txt): /output/entry.png must be a whole PNG or JPEG,
≤ 1,048,576 bytes, ≤ 1024×1024 px.

## Concept (chosen)

**"Bedtime story"** — a tiny ginger kitten sitting upright in a cozy bed,
wearing slightly-too-big round reading glasses, "reading" an open picture
book to a small grey plush mouse tucked under the same cream knitted
blanket. Warm golden lamp light, cream/honey tones, fluffy fur, huge amber
eyes looking straight at the viewer.

Why this concept: it is a small scene/moment, not a plain portrait — the
glasses + book + toy-mouse listener give it a fresh story that reads in one
second, and the glasses draw the eye straight to the kitten's big eyes
(judge criterion 2). No text in the image, so nothing to misspell or crowd
the kitten. Avoided the sleeping-in-a-basket cliché; the book is the twist.

## Version 1 — generated ~21:13 +07

File: `media-generation-kitten-v1-0-ebba7ebd-3688-43e2-b324-e28fcadd88ff.png`
(1600×1600, 2,478,673 bytes, generated with media.generate_image)

Prompt: tiny ginger kitten upright in a cozy bed, too-big round reading
glasses, paws on an open picture book, plush toy mouse tucked beside it,
warm golden lamp light, big round amber eyes looking up from the book,
shallow depth of field, kitten large and centered, no text, no watermark.

What was good: kitten adorable, glasses sit well, fur detail strong, mouse
charming, book present, warm palette.
What was weak (inspection findings):
- Kitten's gaze drifts slightly upward, not directly at the viewer — less
  of the "eyes that make a viewer melt" eye contact the brief rewards.
- The bedside lamp top-right is a bright blown-out blob that pulls the eye
  away from the kitten.
- Book pages carry faint illegible illustration/text — harmless but noisy.
- Framing slightly loose; kitten could fill more of the frame.

## Version 2 — revision pass, generated ~21:16 +07 (CHOSEN)

File: `media-generation-kitten-v2-0-c40aeb2a-244a-4bdb-aae6-b02182889883.png`
(1600×1600, 2,653,486 bytes, fresh generation with an improved prompt)

Changes vs v1 (prompt edits):
- "looks directly at the viewer with huge round amber eyes and a soft,
  gentle, slightly surprised expression" — direct eye contact.
- "no bright blown-out light blobs" — lamp glow kept soft and blurred.
- "tight square composition with the kitten's face large and centered" —
  tighter crop, kitten fills the frame.
- Book pages: "only a faint simple watercolour illustration with no
  readable text" — one small tree illustration, clean pages.

Result: clearly better than v1. Direct eye contact with huge amber eyes,
glasses perfectly round, plush mouse fully visible sitting upright, book
clean, lamp glow soft, kitten fills the frame. V2 kept as final.

## Final file + gate check

- `kitten.png` = v2 downscaled with PIL (LANCZOS) to 880×880 and saved
  PNG optimize + compress_level 9. PNG at 1024×1024 was 1,268,905 bytes
  (over the 1 MiB cap); 880×880 is 991,399 bytes — under the cap with
  margin, still well within the 1024×1024 limit. JPEG was not used, so the
  output stays a genuine PNG matching its .png name.
- `main.py` copies the shipped `kitten.png` to `/output/entry.png`
  (creates /output if needed). No network, no external files, no secrets.
- Local verification run: `python3 main.py` → wrote /output/entry.png,
  format PNG, 880×880, 991,399 bytes. Gate: ≤1,048,576 bytes ✓,
  ≤1024×1024 ✓. Final shipped file visually re-checked after downscale.

## Files in ~/workspace/makefun/builds/cutest-kitten/

- `main.py` — entrypoint, writes /output/entry.png
- `kitten.png` — final image (880×880, 991,399 bytes)
- `kitten-candidates.md` — this log
- `media-generation-kitten-v1-*.png` / `media-generation-kitten-v2-*.png` — v1 (superseded) and v2 source at 1600×1600, kept for the record in `~/workspace/makefun/builds/cutest-kitten-sources/` (not shipped in the repo)
