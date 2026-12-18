# Version History entries added by deploys

Each deploy adds its entry to the artifact's Documentation page (the `history` section of `DOCS`, in Version History).
They're copied here so the artifact's source (`template.html`) can take them in too; otherwise its next build drops them.

## Dec 1: Versions 14 and 15

The "Next version" entry became Version 14, with these lines added above its existing items:

```js
    ["Version 14", "Dec 1", "New hoyas, hoya details and hybrids", [
      `Caudata, Dolichosparte and Phuwuaensis join the collection (87 hoyas), and the hoya details edited in the builder (care notes, sources and more, for 26 hoyas) are written into the page, since the public site can't read the database.`,
      `The hybrid glass pictures for Cv Ruthie and Patricia drawn ahead of time. Eight designs updated: Affinis, Alagensis, Campanulata, Cinnamomifolia Purpureofusca, Cutis-porcelana, Decipulae, Imbricata Maxima and Praetorii. Endauensis and Macgillivrayi under their corrected names, with the old addresses still working. Every picture redrawn for the new 3D drawing.`,
      `The flower builder stays in the page's code, since the rest of the page now shares much of it, but it can't be reached; the reference photos left the public site.`,
      `Also published here, from the collection site (Nov 26 to 27):`,
      // ...the Next version entry's existing items
```

Added after it:

```js
    ["Version 15", "Dec 1", "Documentation stays in the artifact", [
      `This documentation and the Tools menu left out of the public site; <code>#docs</code> opens the home page there.`,
      `Deploys now record what is live and redraw only the hoyas whose design, name or 3D drawing changed; everything else is reused.`]],
```

## Dec 1: Version 16

Added after Version 15:

```js
    ["Version 16", "Dec 1", "Theme and hybrid parents", [
      `Light and dark mode follow the system setting from the first frame, and on phones the browser's toolbar takes the page's background.`,
      `A hybrid's parents are shown as cards tinted with their flower's color; a parent that's in the collection links to its own page.`,
      `Motion respects the reduced-motion setting, and every animation takes its easing from the same shared curves.`,
      `Praetorii's design updated (denser hairs, a new angle behind the name): its four pictures and name shadow redrawn. Imbricata Maxima's accent color changed; its pictures stayed the same. The other 85 hoyas' pictures were reused.`]],
```

    ["Version 17", "Dec 2", "Poster Cards", [
      `A second card layout, chosen in Tools: <b>Classic Cards</b> or <b>Poster Cards</b>, kept in the browser and crossfaded when it changes. Poster cards are square, with the name in Panchang (the last word in bold at one size for every hoya, letters spread to fill the line), a big umbel between the two names, and a tinted pill with the origin and status, concentric with the card's corners.`,
      `With poster cards, Panchang becomes the display face across the site: the collection's title is set in frosted letters over the day's gradient, plant titles run the full width, and the Bloom and Leaves titles sit along the foot of their cards behind the pictures.`,
      `The day's gradient eases in once drawn, and the hero's grain is lighter.`,
      `Humidity ranges added for Bella, Cv Ruthie, Elliptica, Ischnopus, Odorata, Platycaulis, Retusa, Soligamiana and Verticillata.`,
      `Bella's and Cinnamomifolia's designs saved: Cinnamomifolia's picture behind the name and its name shadow redrawn; Bella's pictures came out the same. The other 85 hoyas' pictures were reused.`,
      `On the public site the Tools menu stays, holding only the two card layouts.`]],

    ["Version 18", "Dec 2", "Favicon", [
      `A favicon: the flower from the hybrid pictures in white, centered on its weight in a round black at 60%, so it reads on light and dark tabs. It comes as an SVG and a transparent PNG, and there's no separate home-screen icon, which Safari was showing on a light square.`,
      `All 87 hoyas' pictures were reused.`]],

    ["Version 19", "Dec 2", "Collection title", [
      `The collection's title is two layers: black (white in dark mode) at 60% on top, over a sharp copy of the letters blended into the day's gradient. With poster cards the top layer's frost is drawn from what really lies behind the letters, blurred.`,
      `On the page's first load the title's letters ease from their thinnest weight to their full weight.`,
      `A plant page's name takes black or white by its flower color's lightness, the same color as a home card's name when hovered.`,
      `All 87 hoyas' pictures were reused.`]],

    ["Version 20", "Dec 3", "Drifting gradient", [
      `The day's gradient drifts: each color moves on to its neighbor every 6 seconds, looping through the whole card at a steady pace (still with reduced motion). Two of the day's colors show at full strength, and in the light theme every color is kept light so the dark title stays easy to read.`,
      `With poster cards the title's frost is a live, blurred copy of the gradient seen through the letters, so it drifts with the colors and grows with the title's weight on first load.`,
      `A new line under the title: "Hoyas have become a bit of an obsession for me. This is where I keep all of mine, and everything I keep learning from them along the way." It's white over the gradient in dark mode.`,
      `On a plant page, the link back home stays pinned at the top corner once the page scrolls up to it. The controls sit 4px in from the page's margins.`,
      `In the dark theme the home cards' names are near white with a touch of the flower's hue.`,
      `Dividers are 1px pills in the text color at 60%.`,
      `Affinis' design saved: its picture behind the name and its name shadow redrawn. The other 86 hoyas' pictures were reused.`]],

    ["Version 21", "Dec 3", "Back link", [
      `The controls sit 4px in from the page's side margins only, no longer from the top.`,
      `On a plant page the link back home stays where it is until the page scrolls it up to 4px from the top, and stays pinned there.`,
      `All 87 hoyas' pictures were reused.`]],

    ["Version 22", "Dec 3", "Glass back link", [
      `The link back home is liquid glass: a WebGL shader molds a thick glass rim that bends what's behind it (refraction strength 3, red and blue split a little), with a frosted fill and a bright rim light, redrawn about 30 times a second so it follows scrolling and the theme.`,
      `Where WebGL isn't available it falls back to plain glass: a 2px blur with more vivid color, a 20% tint and a bright rim. Chrome also bends the background through an SVG lens; Safari gets the same glass without the bend.`,
      `The back link no longer pins in the flower builder.`,
      `All 87 hoyas' pictures were reused.`]],

    ["Version 23", "Dec 3", "Back link", [
      `The liquid glass on the back link is taken out again: the link is back to its usual look. It still pins 4px from the top, and still not in the flower builder.`,
      `All 87 hoyas' pictures were reused.`]],

    (Versions 24 to 38 were written in the artifact by the other session; they're in template.html's source already.)
    ["Version 39", "Dec 4", "Poster cards only", [
      `The poster cards are the site's only layout: the Classic Cards and Poster Cards choice is gone from Tools (the classic layout's styles are kept, unused). On the public site the Tools menu is gone with it.`,
      `Lost plants look like the rest, marked only by their skull status icon, and stay in place in the chosen order instead of going to the end.`,
      `The Tools menu's rows are 40px, with the buttons' spacing rule, and its card is concentric with them.`,
      `The hero's grain is finer and a little lighter, and the title's frost blur is 10px.`,
      `The Corona Study stays in the artifact: on the public site #corona opens the home page.`,
      `On the public site every hoya's umbel pictures (front, three-quarter and thumbnail) were drawn again for the new peduncle colors; the single flower and leaf pictures, the name shadows and the hybrid pictures were reused.`]],

    (Versions 40 to 82 were written in the artifact by the other session.)
    ["Version 83", "Dec 8", "Public site: new coronas, stems and the Overview", [
      `The public site catches up with Versions 40 to 82: the Overview page (#notes) is on it, and the Corona Study (#corona) and Stem Study (#stem) stay in the artifact, so on the site those addresses open the home page. Multiflora Javanica Thai's old address leads to Multiflora Thai.`,
      `The site doesn't carry the 3D renderer, so designs saved before the new corona and stem models aren't converted there; it only reads their colors, and their pictures come drawn already.`,
      `On the public site every hoya's pictures were drawn again with the new coronas, stems and nodes (umbel front, three-quarter and thumbnail, the single flower and 86 leaves), and 81 name shadows with them; the hybrid pictures were reused.`]],

    (Versions 84 to 103 were written in the artifact by the other session.)
    ["Version 104", "Dec 8", "Favicon", [
      `A new favicon: a hoya flower in 50% gray with a small flower cut out of its middle, so the tab color shows through it on light and dark tabs. It comes as transparent PNGs at 32, 64 and 192px, in place of the round black icon.`,
      "All 87 hoyas' pictures were reused."
    ]],

    (Version 105 was written in the artifact by the other session.)
    ["Version 106", "Dec 8", "Favicon on a solid square", [
      `The favicon is the hoya flower in near-white, at the size it was drawn, on a solid gray (#808080) square, no longer transparent: Safari put transparent icons on its own gray badge. It comes as an SVG, PNGs at 32 and 192px, a 180px Apple touch icon for Safari's favorites and the home screen, and a one-color mask icon for Safari's pinned tabs.`,
      "All 87 hoyas' pictures were reused."
    ]],

    ["Version 107", "Dec 8", "Green favicon", [
      `The favicon is the hoya flower in a strong green (#A7CC00) on a transparent background, at the size it was drawn. Safari puts a favicon on its own badge only when it doesn't stand out against the tab bar; this green does on light and dark bars, the way YouTube's red does. It comes as an SVG, PNGs at 32 and 192px, a 180px Apple touch icon and a one-color mask icon for Safari's pinned tabs; the public site also has a favicon.ico (16 to 64px) and a web manifest with 192 and 512px icons.`,
      "All 87 hoyas' pictures were reused."
    ]],

    ["Version 108", "Dec 8", "Site without the Overview", [
      `The public site catches up with Versions 84 to 107 but leaves out the Overview page (#notes): its button at the end of the home page's search row and the About the Soil button on each hoya's Care card go with it, and #notes opens the home page. The Care card still says the hoya is planted in the collection's soil mix. The Overview stays in the artifact.`,
      "Every hoya's pictures were redrawn for the new drawing (RENDER_V 47), with 14 updated designs: Affinis, Albiflora, Archboldiana, Blashernaezii and its Siariae Red and Yellow Pink, Campanulata, Cinnamomifolia and Purpureofusca, Hypolasia, Imbricata Maxima, Lauterbachii, Macgillivrayi and Multiflora Thai."
    ]],

    ["Version 109", "Dec 9", "Panchang keeps its kerning", [
      `Poster titles set their letters one by one and spread them across the width. Each gap now keeps Panchang's own kerning for its pair on top of the even spread, so letters sit where the face places them however far apart they are: in HOYA the gaps after O and Y are narrower than the one after H, as the face tucks Y under the O and the A under the Y. Words are measured at their kerned width for fitting. This applies to the home cards' names, the hoya pages' name boxes and color forms, and the big titles.`,
      "All 87 hoyas' pictures were reused."
    ]],

    ["Version 110", "Dec 9", "Open card titles in Panchang", [
      `The titles inside the open Scent and Origin cards (and Hybrid of, on a hybrid's origin card) are set in the display face, Panchang, in capitals at the label size, spaced a little wider than the face's own spacing (.06em) with each pair keeping its kerning, in place of the monospace label face. They keep their tint and their entrance.`,
      "All 87 hoyas' pictures were reused."
    ]],

    ["Version 111", "Dec 9", "Pager arrows without labels", [
      `The previous and next cards at the foot of a hoya's page drop their Previous and Next labels. Each shows only a arrow (16px) at the top, the left arrow on the previous card and the same arrow turned around on the next one, muted like the label was and taking the card's text color on hover. Screen readers still hear Previous or Next before the name.`,
      "All 87 hoyas' pictures were reused."
    ]],

    ["Version 132", "Dec 9", "Public site catches up with Versions 108 to 131", [
      `The public site now has Panchang keeping its kerning in the spread titles (Version 109), the open Scent and Origin card titles in Panchang (110), and the previous and next cards at the foot of a hoya's page with just an arrow, at 16px (111, then halved). The Overview page and its button stay off the site, and so does the new Loader Study: #notes and #loaders open the home page. The Care card's soil mix is plain text there, because its link went to the Overview.`,
      "Six hoyas' pictures were drawn again for the designs changed today: Affinis, Blashernaezii and its Siariae Red and Yellow Pink, Cinnamomifolia Purpureofusca and Lauterbachii. The other 81 were reused."
    ]],

    ["Version 133", "Dec 9", "The Overview on the public site", [
      `The Overview page (#notes) is on the public site again, with its button at the end of the home page's search row and the soil mix pill on each hoya's Care card. Its Flower Sizes dome is drawn live from each flower's 3D model, so the site now carries the 3D renderer for it; the flower builder stays off. The dome takes a moment to appear the first time. The Loader Study, the Corona Study and the Stem Study stay off the site.`,
      "All 87 hoyas' pictures were reused."
    ]],

## Dec 10: Version 161

Added after Version 160 ("Export Data") in the `history` section of `DOCS`:

```js
    ["Version 161", "Dec 10", "Deploy with GPU pictures", [
      `Every hoya's pictures on the public site are the ones the artifact drew with the GPU, copied from its renders folder instead of being redrawn in a 40 minute software bake. The three hoyas the folder doesn't hold (Caudata, Dolichosparte and Phuwuaensis) use the pictures saved with their designs.`,
      `The Overview page and its 3D size dome stay on the site. The home page's All, Alive and Lost filter is removed, so every hoya always shows; search and sorting stay.`,
      `The designs and hoya records come from Export Data (Version 160), so the site always has the current ones.`]],
```

## Dec 10: Version 163

Added after Version 162 ("Export Pictures") in the `history` section of `DOCS`:

```js
    ["Version 163", "Dec 10", "Deploy from the pictures zip", [
      `The public site's pictures for all 87 hoyas come from the zip the Export Pictures item saves (Version 162), copied straight into the site's renders folder, so a deploy no longer redraws anything or reads the artifact's storage. The name shadows are baked from the new three quarter pictures. Multiflora Thai's pictures are kept under both of its names, as before.`]],
```

## Dec 14: Version 189

Added after Version 188 ("Gradient blend points") in the `history` section of `DOCS` (already in template.html, written there directly):

```js
    ["Version 189", "Dec 14", "Public site catches up with Versions 164 to 188", [
      `The public site now has everything from Versions 164 to 188: the flower builder's changes to how flowers are drawn (gradient blend points, glass coronas, hair shadows, the longer center stalk and more), the Light card before the Care card on each hoya's page, and the grammar fixes in the care notes. The Tools menu's export items are gone from the collection site, so the deploy now uses #deploy-export.`,
      `All 87 hoyas' pictures and the two hybrids' glass pictures were drawn again on the GPU, since the 3D drawing changed, from the current saved designs (including Celata's new corona and Coronaria White's new umbel). Their name shadows were baked again.`,
      `The flower builder stays off the public site; the Overview and its size dome stay on.`]],
```

How this deploy got its files: the artifact opened at `#deploy-data` saves flowers.json and plants.json as one zip, and at
`#deploy-export` draws every hoya's five pictures and the hybrids' glass pictures on the owner's GPU and saves them as
zips of four hoyas each (resumable; `#deploy-reset` starts over). Unzip them all and copy `renders/*` in, then copy
`multiflora-javanica-thai-*` to `multiflora-thai-*`. `build.py`'s builder route cut was updated for the route's new
two-line form.

## Dec 17: Version 190

Added after Version 189 in the `history` section of `DOCS`:

```js
    ["Version 190", "Dec 17", "Public site catches up with today's builder work", [
      `The public site now has the builder's work since Version 189: Spot Softness and Underside Spots, paint-splash leaf splashes (Imbricata's spreading from the stalk with no seams, and its leaf dip), Base Thickness, the column's color gradient, the peduncle's own color, separate stem, peduncle and pedicel roughness, the fixed leaf stems, and the name box umbel keeping its desktop placement at every width.`,
      `The Overview ends on the new Created By Leonardo Sansonovicz card, with its sheen that follows the pointer or the phone's tilt.`,
      `All 87 hoyas' pictures were drawn again, since the 3D drawing changed, from the current saved designs (including Imperialis Pink's corona and corolla taken from Imperialis Red). They were drawn on the GPU, along with the two hybrids' glass pictures, and their name shadows were baked again.`,
      `The "pictures may be out of date" note no longer pops up on the public site: it has no database, so it showed on every visit.`,
      `The flower builder stays off the public site; the Overview and its size dome stay on.`]],
```

How this deploy got its files: the data came from the database directly (`db_query`), since the artifact's
download prompt held up `#deploy-data`; the pictures from `#deploy-reset` then `#deploy-export` on the owner's GPU
(Chrome must allow claude.ai to download multiple files). `build.py` now stops the design system and documentation cut
at the Overview's credit card (`/* the credit card at the foot of the Overview (#notes-credit)`), and drops the
"pictures may be out of date" toast.
