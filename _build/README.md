# How the published site is built

GitHub Pages skips this folder (its name starts with `_`), so nothing here is published.

The site is built from the **Hoya Collection** artifact. The artifact keeps three things in its own database that the published site can't reach: saved flower designs (`flowers`), hoyas added or edited in the builder (`plants`), and the hybrids' glass pictures (`hybrids`). Its pictures live in the artifact's own storage. So everything is written into the page or drawn here and published in `renders/`.

1. Copy the artifact's `index.html` to `_build/artifact-index.html`, and its `fonts/` to the repo root. Skip `photos/` unless the builder stays (see step 7) and the artifact's plant pictures in `renders/` (drawn again in step 5). Keep its `renders/hybrid-glass-*.webp` maps in a scratch folder: step 5 needs them to draw the hybrids.
2. Export the saved designs (collection `flowers`) as a JSON list of each document's `data` to `_build/flowers.json`. An `images` field, if present, is ignored.
3. Export the hoya records (collection `plants`) as `{id: data}` to `_build/plants.json`. They add hoyas (with no `base`) and change the info of shipped ones.
4. Trace the SF Symbols into SVG. The artifact writes its icons as SF Symbol characters, which only show where SF Pro is installed. The tracer is the artifact's own `tools/trace_icons.py.txt`, saved here as `trace_icons.py`. Stage `/Library/Fonts/SF-Pro.ttf` from Leo's Mac (never commit it), copy the page to a scratch file, then:
   `python3 _build/trace_icons.py <traced.html> <SF-Pro.ttf>`
   It rewrites the page in place. Use `<traced.html>` in place of `_build/artifact-index.html` below.
5. Draw every hoya's pictures with the artifact's own `drawPictures()`, and each hybrid's two glass pictures with its `drawHybrid()`:
   `python3 _build/bake_renders.py <traced.html> _build/flowers.json <scratch> --plants _build/plants.json --glass <glass maps>`
   Each hoya gets five WebP files: `front` (720 px), `three` (1400 px, behind the name), `flower` (520 px), `leaf` (760 px) and `thumb` (216 px). A shipped hoya's files keep its shipped name (so renaming it changes nothing here); an added one is named by its key. Hybrids get `hybrid-<key>-pin.webp` and `-full.webp`. This takes 35 to 45 minutes for 87 hoyas on two cores.
   `renders-raw.sha256` lists the last bake.
6. Bake the name shadows (one small blurred mask per hoya, plus a shared grain tile):
   `python3 _build/bake_shadows.py renders <scratch2>`, then `pngquant --speed 1 --strip --force --ext .png <scratch2>/*-shade.png`, and copy the changed `-shade.png` into `renders/`.
7. Build the page:
   `python3 _build/build.py <traced.html> _build/flowers.json index.html renders --plants _build/plants.json [--keep-builder]`
   With `--keep-builder` the flower builder stays, with its 3D renderer, and the artifact's `photos/` must be in the repo root for its photo reference. It can't save on the live site; the builder says so itself. Without it, the builder can't be reached (no route, no menu item; `#build` links open the hoya's page) and `photos/` can be removed.

`build.py`:
- reads every picture from `renders/`, never from the artifact's storage and never drawn live, with a version made from the pictures themselves;
- removes the design system page (`#design` opens the home page). The documentation page (`#docs`) stays, and with it the design system's tile styles it reuses;
- removes the Overview page (`#notes`), with its Overview button on the home page and the About the Soil button on each hoya's Care card, so `#notes` opens the home page (Dec 8; `--keep-notes` keeps it);
  Dec 10: the Overview and the 3D renderer now stay by default (`--drop-notes` leaves both out, `--drop-renderer` only the renderer), so a plain `build.py` run is the normal deploy; `--keep-notes` and `--keep-renderer` are no longer needed. The home page's All / Alive / Lost filter is cut on every build (its buttons, counts and the status test in the grid filter), so every hoya always shows; search and the sort control stay.
  Dec 9: Leo asked for the Overview on the site, so the deploy ran with `--keep-notes --keep-renderer`. `--keep-renderer` keeps the 3D renderer (`F3D`) for the Overview's Flower Sizes dome, which is drawn live; the builder still goes. `--keep-notes` also keeps the design and documentation styles the Overview reuses (`.sz-*`, `.doc-list`, tiles) and carries the dome code (`sizeDome` to `domePick`) across the documentation cut. The Loader Study (#loaders) stays off the site either way.
- keeps only the pages still published in the header's Tools menu, and removes the menu when none is left;
- replaces the slow `#nu-shadow` filter with the baked shadows;
- writes the designs, the hoya records and the soil drawing into the page, and works out each hoya's colors only once.

It stops with an error if the artifact's code no longer matches one of its cuts.

## Patches for template.html

`patches/` holds changes made straight in the artifact, as unified diffs against the artifact's `index.html` before
the change, so Leo's other session can apply them to `template.html` (`patch -p1 < _build/patches/<name>.patch`).

- `poster-cards.patch` (Dec 2): Tools > Classic Cards / Poster Cards. The poster layout puts the name in Panchang
  (inlined as a data URL, since the artifact is at its 512-file limit), a big umbel, and a tinted pill with the origin
  and status. The choice is kept in localStorage `hoya-cards`. `build.py` keeps the Tools menu for it.
- `panchang-kerning.patch` (Dec 9): poster titles keep Panchang's kerning between each pair of spread letters (`pnKern`, `pnSpread`), and words are measured at their kerned width. Rule from Leo: whenever Panchang's letters are spaced or stretched, keep each glyph pair's default kerning.
- `favicon.patch` (Dec 2): the favicon in the page's head as an SVG and a transparent PNG (the hybrid pictures' flower in
  white on a round 60% black), as data URLs, with no apple-touch-icon, plus the Version 18 entry in the documentation.
- Multiflora Javanica Thai is now Multiflora Thai, and the page asks for its pictures by both names (the plant
  page by the new one, the hero preload and name shadow by the old), so renders/ keeps a copy under each. The
  bake writes the old name; copy its files to multiflora-thai-* after a bake.
- The favicon on the public site is real files at the repo root (favicon.ico, favicon.svg, favicon-32.png,
  favicon-192.png, favicon-512.png, apple-touch-icon.png, safari-pinned-tab.svg, site.webmanifest); the artifact carries the same icons as data URLs.
  build.py swaps the artifact's data-URL icon links for links to these files.

## Icons (Dec 21)

The artifact's page now carries every icon's outline itself (`ICON_DATA`, SF Pro Medium, wght 510) and its static icons
are already SVG, so a deploy uses the page as it is: don't run `trace_icons.py` on it. That script traces the font's
default Regular weight, which is why the site showed lighter icons than the artifact up to Version 191. Run it only if
the page has `span.sf` icons or an `ICON_SET` key missing from `ICON_DATA`, and then trace at wght 510.

## The Overview's flower dome (Dec 22)

The Overview's dome is a still picture that Leo's browser redraws in the artifact after each save. Its current one is the
asset named by `id` in the `flowers` collection's `overview-dome` document. On every deploy, read that document; if its
`id` differs from the last one below, save the asset (`read_asset`) as `renders/overview-dome.webp`. `build.py` points the
page at it and stops if it's missing; the copy written into the artifact's page (`DOME_PIC`) is an old fallback.

Last deployed: `a4d1e05ea51920bee24f192fe9a386d5` (still current in Version 194).
