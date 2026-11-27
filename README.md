# Animal Sounds

Live: https://djessemann.github.io/animal-sounds/

A kid-friendly, offline animal sound board for phones. 24 round photo buttons, 4 per row.
Tap to play; tapping again restarts the sound, and tapping another animal stops the first.
The animal's name shows at the bottom while its sound plays. An "i" button opens the credits.

## Save it to your phone

Open the link once while online, then:
- **iPhone (Safari):** Share → Add to Home Screen.
- **Android (Chrome):** menu → Add to Home screen / Install app.

After that it opens full screen from its icon and works with no connection. Updates download in the
background and show up the next time the app is opened.

## Files

- `index.html` — the finished app. One self-contained file: every sound, photo and the title font
  are embedded as base64, so it works offline. Open it in any browser.
- `assets/audio/*.mp3` — the processed clips (trimmed, faded, mono 64 kbps).
- `assets/images/*.webp` — the processed 320x320 button images (animal cut out from its photo, on a pastel color).
- `assets/fonts/` — Space Mono Bold (SIL Open Font License), used for the title and names.
- `src/template.html` — the page template (layout, styles, playback code). `%%TILES%%`, `%%DATA%%`,
  `%%NAMES%%` and `%%CREDITS%%` are filled in by `tools/gen.py`.
- `src/sound-settings.json` — per-sound playback gain (`gain`, loudness-matched to about -17 LUFS) and
  start offset in seconds (`off`, skips silence so each sound starts the moment it's tapped).
- `manifest.json`, `sw.js` — make it installable and offline. `sw.js` stores `index.html` and the icons.
  **Bump `CACHE` in `sw.js` whenever any file changes.**
- `icon.svg`, `icon-*.png`, `apple-touch-icon.png`, `favicon*`, `og.png` — app icons (the cardinal photo)
  and the link preview image.
- `.nojekyll` — GitHub Pages serves `main` from the repo root as-is.
- `tools/gen.py` — rebuilds `index.html` from `src/template.html` and `assets/`: `python3 tools/gen.py`.
- `tools/make-icons.js` — rebuilds the icons and `og.png`: `node tools/make-icons.js` (needs Playwright).
- `tools/build_*.py`, `tools/offsets.py` — the original audio and image processing scripts. They still have
  absolute paths from the original build machine (`/home/claude/...`) and need the raw source files.

## How playback works

Web Audio API. All 24 clips are decoded into buffers when the page loads. Each tap stops the current
source with a 30 ms fade and starts the new buffer at its `off` offset through a gain node set to its `gain`.
Order of animals, button ring colors (one per animal, matching its photo background) and display names
are set in `tools/gen.py`.

## Credits and licenses

Some licenses require attribution and the in-app credits list must stay. Several sound licenses are
**non-commercial** (CC BY-NC, BY-NC-SA, BY-NC-ND): fine for personal and family use, not for selling.
ND-licensed sounds (chickadee) are not trimmed or faded beyond their start offset.

### Sounds
- **Dog, rooster** — ESC-50 dataset (K. J. Piczak), Freesound clips 191687, 154957 · CC BY 3.0
- **Cat, cow, pig, sheep, frog** — ESC-50 dataset (K. J. Piczak), Freesound clips 214759, 16568, 253084, 119161, 15689 · CC BY-NC 3.0
- **Duck** — Patrik Åberg, xeno-canto XC196991 · CC BY-NC-SA 4.0
- **Owl** — Jarrod Swackhamer, xeno-canto XC520429 · CC BY-NC-SA 4.0
- **Cardinal** — Martin St-Michel, xeno-canto XC179316 · CC BY-NC-SA 4.0
- **Blue jay** — Ryan O'Donnell, xeno-canto XC116374 · CC BY-NC-SA 3.0
- **Chickadee** — Peter Boesman, xeno-canto XC323050 · CC BY-NC-ND 4.0
- **Robin** — Brian Hendrix, xeno-canto XC464766 · CC BY-NC-SA 4.0
- **Crow** — Nathan Pieplow, xeno-canto XC114554 · CC BY-NC-SA 3.0
- **Mourning dove** — Paul Marvin, xeno-canto XC153652 · CC BY-NC-SA 3.0
- **Loon** — Bruce Lagerquist, xeno-canto XC436665 · CC BY-NC-SA 4.0
- **Turkey** — Phil Brown, xeno-canto XC433074 (two gobbles joined) · CC BY-NC-SA 4.0
- **Horse** — craigsmith, Freesound 437110 (Perfect Horse Whinny) · CC0
- **Cricket** — CGEffex, Freesound 102576 (Close persp. cricket chirping) · CC BY 3.0
- **Bear** — Shizhao, Wikimedia Commons: Bear growl.ogg · CC BY 3.0
- **Bee** — Mysid, Wikimedia Commons: Bombus buzz.ogg · Public domain
- **Elephant** — தகவலுழவன், Wikimedia Commons: Elephant voice - trumpeting.ogg · CC0
- **Humpback whale** — Spyrogumas, Wikimedia Commons · Public domain
- **Dolphin** — NOAA Fisheries, striped dolphin recording (filtered) · Public domain

### Photos
- **Dog** — Djmirko, Commons: YellowLabradorLooking_new.jpg · CC BY-SA 3.0
- **Cat** — Alvesgaspar, Commons: Cat_November_2010-1a.jpg · CC BY-SA 3.0
- **Cow** — Keith Weller/USDA, Commons: Cow_female_black_white.jpg · Public domain
- **Pig** — kallerna, Commons: Pig_farm_Vampula_1.jpg · CC BY-SA 4.0
- **Sheep** — Keith Weller/USDA, Commons: Flock_of_sheep.jpg · Public domain
- **Rooster** — Francesco Veronesi, Commons: Red_Junglefowl_-_Thailand.jpg · CC BY-SA 2.0
- **Duck** — Richard Bartz, Commons: Anas_platyrhynchos_male_female_quadrat.jpg · CC BY-SA 2.5
- **Frog** — Charlie Jackson, Commons: Red-eyed_Leaf_Frog_(49661076226).jpg · CC BY 2.0
- **Owl** — Greg Hume, Commons: Bubo_virginianus_06.jpg · CC BY-SA 3.0
- **Cardinal** — USFWS, Commons: Cardinal.jpg · Public domain
- **Blue jay** — Mdf, Commons: Cyanocitta-cristata-004.jpg · CC BY-SA 3.0
- **Chickadee** — Mdf, Commons: Poecile-atricapilla-001.jpg · CC BY-SA 3.0
- **Robin** — Commons: Turdus-migratorius-002.jpg · CC BY-SA 3.0
- **Crow** — Commons: Corvus-brachyrhynchos-001.jpg · CC BY-SA 3.0
- **Mourning dove** — naturespicsonline.com, Commons: Mourning_Dove_2006.jpg · CC BY-SA 2.5
- **Loon** — John Picken, Commons: Gavia_immer_-Minocqua,_Wisconsin,_USA_-swimming-8.jpg · CC BY 2.0
- **Turkey** — Riki7, Commons: Gall-dindi.jpg · Public domain
- **Horse** — Dori, Commons: Horse_headshot_4397.jpg · CC BY-SA 3.0 US
- **Cricket** (great green bush-cricket) — Олег Кудров (Oleg Kudrov), iNaturalist photo 151154153 · CC BY 4.0
- **Bear** — Yathin S Krishnappa, Commons: 2010-kodiak-bear-1.jpg · CC BY-SA 3.0
- **Bee** — Ivar Leidus, Commons: Bombus_lapidarius_-_Melilotus_officinalis_-_Tallinn.jpg · CC BY-SA 4.0
- **Elephant** — Yathin S Krishnappa, Commons: Elephas_maximus_(Bandipur).jpg · CC BY-SA 3.0
- **Dolphin** — Wanax01, Commons: Stenella_coeruleoalba_Ligurian_Sea_02_-_brighter.jpg (cutout via Pelagica) · CC BY-SA 4.0
- **Whale** — Unknown author, Commons: Humpback_Whale_underwater_shot.jpg (cutout via Pelagica) · Public domain

Photos are cropped and cut out from their backgrounds. Bird recordings come from xeno-canto (via the
Papageno app's bundled set); farm sounds from the ESC-50 dataset (Freesound clips); other sounds and nearly all
photos from Wikimedia Commons, with licenses checked on each file's Commons page.
