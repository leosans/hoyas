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

## Dec 21: Version 191

The "Version 191" entry in the `history` section of `DOCS` (its last line records this deploy):

```js
    ["Version 191", "Dec 18", "Light and dark mottling", [
      `Mottling on the corolla is set up like the leaves' mottle now: light and dark patches, each with its own color (Mottling, Light and Mottling, Dark), with Patch Coverage (a few scattered patches to a full camouflage), Dark Patches (how many are dark rather than light), Patch Size and Patch Softness; Mottling sets how strongly they show. Patch Placement and Patch Relief stay. Designs mottled before carry over as light patches only, looking exactly as they did.`,
      `The flowers' cast shadows take 20% less of their tint: where a shadow is deepest it's pulled toward the flower's hue 20% less (at the usual Cast Shadow of .28, about 23% instead of 29%), and the strongest tint is 68% instead of 85%. How dark the shadows are is unchanged, and the leaves' shadows keep their tint.`,
      `Every line of a hoya's name in its name box is the same color now: the variety's line (Pink, Red and so on) took the box's text color, which can differ from the name's.`,
      `Moving a control in the flower builder no longer lags, and the previews can be turned at any moment: the single flower and the umbel are built in the background (two workers running the page's own 3D code), so the page never waits for them. Each shows as soon as it's ready, at full detail, the umbel in every tab; the shapes come out exactly as the page builds them (checked for all 82 hoyas). The column's shape, asked for on every step, is also kept between steps.`,
      `Glass coronas are brighter: the glass tints what shows through it with the corona's hue at full brightness instead of dimming it, its reflections keep their full strength, and it never reads darker than the corona's own lit color, so dark refractions (the flower's shadowed inside, bent through the lobe) are lifted while keeping their pattern. On the glassiest coronas the darkest parts come out 5 to 13% lighter.`,
      `The corona's fused base lets go differently past Base Width: the fade starts with no ease at all and the ease builds up gradually toward the free lobes, which it still meets flat (the curve 1 - (2t - 2t³ + t⁴) over the same 0.35 of the corona size, where it was a smootherstep that eased in at both ends).`,
      `The corona's fused base keeps Revolute Margins and follows Flat or Tubular: each lobe's groove now runs on through the fused underside (and through the Base Thickness dome) at the same depth as on the free lobe, where before the base filled it, and the base's fillet, rim and the dome's edge take the lobes' own section, round at Tubular 1 and flatter with pinched edges below it.`,
      `The umbel keeps its flowers apart using a coarse stand-in of the flower (a few thousand points where the drawn one has 50 to 120 thousand), made a little thicker than the real surfaces so they never pass through each other: laying out an umbel no longer needs the flower built at full detail, and its touching check runs on far less, so heavy flowers lay out several times faster (Mindorensis Pink about 8 times). Flowers sit a hair further apart (about 4% in the median), and fewer layouts have flowers touching than before.`,
      `The column and all its parts (the gynostegium and its tip) take the corona lobes' surface: their Corona roughness and sheen, and their glass when Translucency is on. Seen through a glass lobe, the column still shows.`,
      `The hairs have their own Hair Roughness and Hair Translucency (front and back, each its own), set at 30% and 5% as before: roughness tightens or spreads their glint, translucency lets what's behind show through them and makes them glow when lit from behind.`,
      `The scent card has a new picture: a three-pointed glass form with concave sides, tapering to fine ends that fade out, with part of a twist. The hoya's name sets how far each side swells and how far the twist runs, the scent's colors lie on its faces, and it glows where it overlaps itself. Hoyas with no scent data get a slimmer, quieter version in gray with a touch of the flower's color. The open card shows the same form, larger.`,
      `The scent form's ends taper further and more gradually, narrowing evenly along the whole length to fine tips, so the closed card fits it tip to tip inside its padding. The open card zooms in on it, 2.5 times larger and cropped by the card.`,
      `On the closed scent card, the visible part of the scent form (its tips fade out) fills the card's whole inner width, lining up with the side paddings and the scent word below it.`,
      `On the open scent card, the zoomed scent form shows at full opacity (only its softly faded edges stay soft) and sits higher on the card.`,
      `The open scent card zooms in further on the scent form (4 times instead of 2.5) and sits it higher. As the card opens, the form turns a little around its length and eases into a stop (without the turn when reduced motion is on).`,
      `On the open scent card the zoomed form sits higher still, its middle just above the card's top edge, and its lower edge is never cut off: only the card's top and sides crop it.`,
      `On the closed scent card the scent form is 20% longer (its height kept), so its faded tips run a little into the side paddings.`,
      `The open scent card's zoomed form has exactly the closed card's proportions (the same fit and the same 20% stretch), just zoomed in.`,
      `The hybrid visual on the origin card is now solid glass in the scent visual's language: each parent's flower a glass lens, domed alike front and back, swelling round along its lobes and folding in toward the notches. The second parent's flower sits forward, shows over the first where they overlap and bends it like a lens (index of refraction 1.6), splitting the light into color where it bends hardest, and the two glow where they overlap. Each flower holds more color where it's thicker. On dark cards its effects are more opaque. It's drawn live on both the closed and open card, so it no longer needs saved pictures.`,
      `Opening a hybrid's origin card, its two flowers start from where they sit on the closed card, already at their open card size, and move and turn into their places on the open card, at full pace from the moment the card starts to turn and easing into a stop over a second (in place with reduced motion).`,
      `The origin globe is now glass in the same language as the scent and hybrid visuals, drawn live: a glass ball with the world map on its near side, the land round each place solid in the place color, the sea clear and the far side plain glass, with a soft form shadow and the light splitting into color at its rim. The closed card keeps its framing and pin; the open card's whole globe still turns into place as the card opens. On dark cards the ball is darker, its rim colors more vibrant and the glow round it a deep shadow.`,
      `The flower builder has no page header now: its tinted card holds what it needs. The Hoya Collection button and the theme switch sit at its top left, the hoya (previous, the list, next) in the middle, Go to Page at the top right, and, below the previews, one row of tabs (Flower, Leaves, Name Box and Details, their parts, and each part's Shape, Color and Surface) with the save buttons at its end.`,
      `Published to the public site on Dec 21 with everything above: all 87 hoyas' pictures were drawn again on the GPU, since the 3D drawing changed, from the current saved designs (including the Mindorensis transfers and Imperialis Red's corona), and their name shadows were baked again. The scent, hybrid and globe visuals are drawn live there too. The flower builder stays off the public site; the Overview and its size dome stay on.`]],
```

How this deploy got its files: the data from the database directly (`db_query`); the pictures from `#deploy-reset` then
`#deploy-export` on the owner's GPU. The scent, hybrid and globe visuals are now drawn live with WebGL, so the hybrids'
glass pictures are only a fallback for browsers without WebGL. `build.py`'s builder route cut now includes the route's
`barToBuilder()` call (the builder borrows the header's home and theme buttons).

## Dec 21: Version 192

The "Version 192" entry in the `history` section of `DOCS` (its last line records this deploy):

```js
    ["Version 192", "Dec 21", "The globe turns as the card opens", [
      `The open origin card's glass globe no longer fades in: it's there from the first frame and starts turning at full pace the moment the card opens, settling over 1.6 seconds.`,
      `Closing a scent or origin card, it stays above the cards around it until it has finished shrinking and turning back, so none of them crop it.`,
      `The origin globe's glass is tuned: its edges gather color more gently (edge falloff 1.15), the light splits into color less at its rim (dispersion 0.20), and on dark cards its form shadow is twice as strong.`,
      `The hybrid visual's flowers now take the favicon's flower shape, with its rounder lobes, in place of the hybrid drawing's flower.`,
      `The hybrid flowers' folds toward the notches between their lobes are sharp at the edge and smooth out toward the middle, so they no longer run to the center as a hard line.`,
      `As a hybrid card opens, its two flowers move apart sideways only, at their open card height from the start, each turning about its own middle.`,
      `The hybrid flowers are a little thicker, their domes curve evenly from edge to middle instead of flattening on top, and the front flower sits further forward.`,
      `The hybrid flowers have the favicon's star in their middle: five small petals cut through the glass, each with a rounded rim that catches the light.`,
      `The hybrid's front flower is solid glass: through it, the flower behind shows only bent, as through a thick lens, never its straight outline. The glass bends light more (IOR 2.50), with only a trace of color splitting.`,
      `The hybrid flowers' lobes flow into each other through a soft valley, with no sharp line running from each notch to the middle.`,
      `Each hybrid flower is anchored at its very middle, where the five petals of its star meet: its glass is built round that point, and it is placed, sized, turned and moved by it.`,
      `In the flower builder, the parts' tabs and each part's own tabs have icons. Only the chosen tab shows its name; the others are round and show just their icon, with the name on hover.`,
      `Those tab rows keep one width whichever tab is chosen, set by their longest name: the chosen tab fills the room there is, its icon and name in the middle, the gaps between tabs stay the same, and the pill slides in one eased move.`,
      `Every segmented control has the same hover: a tab that isn't chosen shows its shape in a faint fill, and its label or icon darkens.`,
      `In the flower builder, the list of hoyas opens centered under the hoya's name.`,
      `The builder's list of hoyas stays still under the mouse: pointing at a row near its top or bottom no longer makes the list jump.`,
      `The Created By card at the foot of the Overview just says Created By Leo, and it's a lot less tall, with the top of the flower dome showing at the size it was.`,
      `On a phone, that card's colors follow the scroll instead of the phone's tilt: the light crosses the flowers as the card comes into view. The Enable Tilt button is gone.`,
      `Published to the public site on Dec 21 with everything above. No design had changed, so every hoya's pictures stay as they were. The site's icons now have the collection's own Medium weight; they were being traced a little lighter. The flower builder stays off the public site; the Overview and its size dome stay on.`]]
```


## Dec 22: Version 193

The "Version 193" entry in the `history` section of `DOCS` (its last line records this deploy):

```js
    ["Version 193", "Dec 22", "Smoother lobes, margin curl and new builder icons", [
      `The flower builder's Flower, Corolla and Corona tabs have their own icons: one hoya flower, whole for Flower, its outline strong for Corolla and its star strong for Corona, the rest faint.`,
      `The Shape, Color and Surface tabs of the corolla and the corona have their own icons too: the whole flower for the corolla and the corona's five lobes for the corona, each filled in faintly, filled in solid, and with fine lines across it. Going between Corolla and Corona, the icons that differ fade into each other.`,
      `On the Umbel tab the Stalks group is split by part: Pedicels (length, thickness, spacing, roughness and color) and Peduncle (length, roughness and color), after the Calyx. The hairs all three share are in one group, Stalk and Calyx Hairs.`,
      `In the flower builder the color picker opens for a color that has not been set yet, such as the peduncle's, which follows the pedicels' until it has its own. Before, it stayed in the last color's group.`,
      `The flower builder's Leaves has one row of tabs in place of two: Outline, Form, Veins, Color, Surface, and Stem & Nodes, so nothing sits under Blade anymore.`,
      `On phones, the rows of controls at the top of the flower builder are 8px apart, the same as the rows of tabs below the previews, and the color sliders sit clear of their names. Go to Page is a circle wherever it shows only its icon.`,
      `The origin card opens just tall enough for its globe. As the globe settles, the card grows to its full height and the title and the list of places come in, one after another.`,
      `On the home page's first load, the collection box's gradient fades in first, and then the title grows in with the text under it. The gradient also shows sooner, without waiting for its still picture.`,
      `On the closed scent card the word sits on top of the scent visual again: the visual is behind the text, a little above the middle of the card, so a tall one is no longer cropped at the bottom.`,
      `52 more hoyas have a short note on how or where they grow in the wild, under the places on their open origin card: the forest, what they climb or cling to, and the elevation, wherever a source records it.`,
      `Memoria's origin is now the Philippines (it said Indonesia), and Burtoniae, which had none, has the Philippines too.`,
      `More origins and wild habitat notes, with the International Plant Names Index as one of the sources: 14 more hoyas have a note, Balaensis, Ilagiorum and Soligamiana name the place where they were first collected, Blashernaezii comes from Catanduanes, Burtoniae from Luzon and Panay, and Samoensis from Samoa as well as Vanuatu.`,
      `The scent visual has new defaults from the Scent Shape Lab: its ends taper more gently over a longer stretch and fade out further in, and the No Scent Data form is slimmer, with more variation along its sides.`,
      `On the open scent card the visual is the same see-through glass as on the closed card, only zoomed in: it no longer shows at full opacity.`,
      `The origin globe has new defaults from the Scent Shape Lab: the land is a little more solid, the light sits higher on the right, the highlights are brighter, the shadow is softer on light cards, and the glass glows less where it overlaps itself.`,
      `Margin Curl Reach, a new control beside Margin Curl, sets how far in from each edge the curl goes, up to nearly the middle of the lobe. Lobe Margins no longer changes the curl's size. The curl runs along the whole margin, a little stronger at the middle of the lobe, and blends out to nothing at the fused part and at the tip. The roll is wide and open, so more curl folds more of the lobe over instead of winding the edge tighter. A saved flower keeps its look until Lobe Margins, Margin Curl or Margin Curl Reach is moved on it.`,
      `Two hard lines on the corolla are gone: one down the middle of each lobe, one where two lobes meet. Margin Bend is now a smooth curve unless Bend Sharpness is set high (from about 0.7), the valley between two lobes is wider and rounder, and the shading no longer breaks along those lines. Every hoya's pictures are redrawn (RENDER_V 52).`,
      `The flower builder's Name Box tab is now called Header. The Leaves tab and its parts, Header and Details have their own icons. On phones, the first row of tabs shows icons, and only the chosen one shows its name.`,
      `Published to the public site on Dec 22 with everything above: every hoya's pictures are the ones redrawn on the GPU for the smoother lobes, and their name shadows were baked again. The flower builder stays off the public site; the Overview and its size dome stay on.`]]
```

How this deploy got its pictures: `#deploy-export` now hands over a hoya's stored pictures when they match its current
design, and draws only the others, so after a `#deploy-redraw` the export takes about four minutes, in four zips.


## Dec 23: Version 194

```js
    ["Version 194", "Dec 23", "Visuals drawn in the background, icon tabs in the first row", [
      `In the flower builder, the first row of tabs (Flower, Leaves, Header and Details) works like the rows below it on every screen: each tab is a round icon, and only the chosen one shows its name.`,
      `On phones, the scent visual on the closed scent card is about a third wider, running almost from one side of the card to the other.`,
      `The Stem & Nodes icon no longer has tiny white notches where the inner veins cross the stem.`,
      `The scent, globe and hybrid visuals are drawn in the background, apart from the rest of the page, so opening a hoya, turning a card and scrolling no longer wait for them. In browsers that can't do this (Safari before 17), they're drawn as before.`,
      `In the flower builder, the pictures made when a flower is saved or redrawn, the leaf previews and the Header preview are also made in the background, so the page stays free while they're drawn. The pictures are the same as before.`,
      `Opening or leaving Stem & Nodes in the flower builder, the Single Leaf and Nodes previews stay in place and ease to their new widths while the first card folds away or opens. Before, they jumped.`,
      `Published to the public site on Dec 23 with everything above. No pictures needed redrawing. The flower builder stays off the public site, so visitors get the visuals drawn in the background and the wider scent on phones.`]]
```

No design, record or picture had changed since Version 193, so only the page was built again. The published page draws the
scent and globe visuals in a worker (`VIS`), which copies the code it needs from the page's own script: `build.py` must keep
`BG`, `VIS`, `SCENT3D`, `HYB3D`, `GLOBE3D` and the inline d3 and topojson scripts, comments at their start included.


## Dec 31: Version 195

```js
    ["Version 195", "Dec 31", "New leaf veins, corolla veins, translucency and subsurface scattering, one slider for where the lobes part", [
      `The background blur behind the frosted components (buttons, segmented controls, dropdowns, search) is 10px, down from 16px.`,
      `In the flower builder, Lobe Width is gone: it set the same thing as Fused Part, which now does it alone, at the top of Lobe Outline. Fused Part sets where the gaps between the lobes begin, and the lobes it sets are always the broad, straight-sided ones that Lobe Width gave at its highest.`,
      `The corolla has two new groups on its Surface tab. Translucency lets what lies behind a petal, stalks, other flowers and the page, show through it softly, and lets light from the far side brighten it. Subsurface Scattering makes petals glow as light spreads inside them, with its own depth and color. The scattering is worked out from the picture already drawn for the cast shadows, so the previews stay quick, and the saved pictures use the very same drawing. Both start off, so no flower changes until you use them.`,
      `The corolla can have veins, in a new Veins group on its Surface tab. Three patterns to choose from: Parallel, Branching and Net. They are grown inside each lobe's own outline, so they follow its shape, and every loose end fades out. You control their color, intensity, ramification (at 0, only the central vein of each lobe), width, softness, relief and placement. Until you pick a color, they take the petal's, deeper; Match Petal goes back to it. Translucency and scattering leave the veins solid. They start off, so no flower changes until you turn them on.`,
      `The scent visual turns smoothly as its card opens. It was fitted again whenever the card's width changed by a pixel on the way, which shook it; now it takes the open card's size once and keeps it for the whole turn.`,
      `In the flower builder, a slider's handle is drawn as part of its range, so the two can no longer come apart. Pressing further along a slider glides there. Twist shows its amount without a minus sign, since each lobe picks its own way.`,
      `Basal lobes are part of the leaf instead of a shape added to it. The leaf's own base opens downward from the stalk, so the margin is one curve from the stalk, round the lobe and up to the tip, with no step at any amount. The leaf's 3D mesh follows it: rows are added as the lobes grow, the cells keep their size, and at 0 there is nothing extra. The veins still run into the lobes.`,
      `The tips of the leaves are redrawn. The mesh wraps around the end of the leaf instead of running into it, so round tips no longer bunch up, and the blade keeps its thickness right to the edge. A wavy margin carries on over a round tip, and a thick leaf can't curl tighter than its own thickness.`,
      `Leaves have a sharper edge. The top and the underside come together at an angle at the margin instead of rounding over, and thick leaves start thinning further in, so they end in a real edge too.`,
      `Tooltips are the site's own: one dark pill in place of the browser's hints. Moving from one control to another close by makes the same pill travel there and change its words.`,
      `Sliders with few steps are magnetic. The handle holds at each step, slips across to the next and settles there, and sliders with 9 steps or fewer show dots where the steps are.`,
      `The corolla's veins are drawn like the leaves'. They flow into one shape, thicker where they meet, instead of lying over each other. Net and Branching grow with the leaf's web of cells, fitted to each lobe, and Ramification makes it spread outward from the long veins. Net has a Cell Size.`,
      `The corolla's veins no longer show in their own color on the underside. There they are only a faint, slightly darker shade of the underside's color, with none of their clouds.`,
      `Every hoya's pictures are redrawn (RENDER_V 53) for the new translucency, shade, corolla veins and sharper leaf edges.`,
      `Translucency is rebuilt. It used to mix the flower with a picture of what is behind it; now light goes into the petals and the corona, crosses their real thickness, scatters and comes back out in their color, so they stay solid and glow. A petal is one body, front and back together: light crossing it takes the color of both sides, and what is behind only shows as soft, scattered color, never as a sharp image. Where petals overlap, light is filtered by each one in turn, up to five deep in the pictures and two in the builder. Overlaps turn more solid, in the petal's own color, and their shade is a deeper, warmer version of that color, as in photos of Campanulata and Blashernaezii. Petals let less light through toward the center, where the pedicel joins, in one long, even ramp. The corolla and the corona each have their own Translucency, Milkiness and Color Depth.`,
      `The corona is shaded the same way as the petals: its shade, and the shadows that fall on it and on the column, are a deeper version of its own color. The Corona Shading color is gone from the flower builder, since the shade no longer needs one. Corona Sheen is gone too: the corona's highlights are white light with a hint of its own color.`,
      `Lobe Bend Sharpness is new in the corolla's Lobes card: from an even arc along the whole lobe to a crisp fold at its base, which runs straight across the lobe as it sharpens. Lobe Tip Roundness goes up to 1, past round into broad, blunt tips. Lobe Curl now goes from -2 to 2: past 1 the roll moves down from the tip until the whole lobe rolls round, for strongly reflexed flowers such as Hoya sigillatis.`,
      `Every hoya's pictures are redrawn (RENDER_V 55) for the new tube, the corrected margins and the closer umbels.`,
      `The tube is shaded smoothly: its light comes from the exact surface instead of the mesh's long triangles, the mesh fans out evenly inside it, and the waves flatten out toward the center instead of pinching into lines.`,
      `The tube has relief: five waves run from the fused part between the lobes down to the center, following the tube's curve and fading into the lobes' bases and the margins beside them. A new Tube Waves slider sets how strong they are, and below 0 turns them around: normally the fused part is a ridge in flowers that open forward and a groove in ones that bend back.`,
      `The tube turns into the lobes without a ring. The turn follows the lobes now: it starts deeper in the tube between them, over the fused part, and farther out along each one, so their shape carries on into the tube. A new Tube Blend slider sets how much (0 is the old, circular turn).`,
      `The corolla's rounded edge follows margins that curl past a quarter turn. It used to flip to the wrong side there, which left a small dent with a sharp corner partway along each lobe's margin (clearest on Odorata).`,
      `The builder's Details tab is the hoya's page now: the same cards in the same order, drawn from what's being edited. Each card has a pencil that flips it over to its fields, the way the origin and scent cards open, and it turns back showing the change. The scent and origin keep their visual in sight while they're edited. The source, the soil notes and deleting are in a card of their own at the end, since the page doesn't show them.`,
      `The umbel's flowers keep apart using a much truer stand-in: it is taken from the drawn flower itself, with its latest bends, curls, margins, corona and tails, where it used to be a separate, very coarse flower wrapped in a thick margin. They also nestle now: before any layers start, flowers that would meet slide a little apart along the dome and turn to slot into each other's gaps, so umbels close further with no flower running into another. Past that point they clip less than before when the layers begin.`,
      `The corona's Midline is a radial gradient on the top of each lobe now, centered on the top's inner point: strongest there, then fading and blurring more and more on its way out, and spilling a little over the lobe's edges. Midline Reach sets how far it spreads and Midline Softness how gradually it fades. It has its own two-color gradient, with a color for the center and one for the tips and stops to set where they meet.`,
      `Gradient stops in groups with a switch (the corona's Midline) are no longer cut off at the edges.`,
      `Saving in the builder first checks what changed and only redraws the pictures that show it. Text, scent, accent and the header's position draw nothing; the header's angle only redraws the header; leaf edits only the leaf picture; umbel, pedicel and stalk edits the hoya's own pictures. The Overview's dome is only drawn again when a flower itself, or its width, changes.`,
      `The builder's Details tab now has scent profiles. The Scent group shows the card's visual, the profile in use and the word in the notes that chose it. Keep it on Automatic, or pick a profile yourself: a picked one shows only its own three colors. Any profile can be edited (its name and colors, on every hoya that shows it), and new ones added; a shipped one can be put back as it was.`,
      `Broad, blunt lobes (high Lobe Tip Roundness) no longer show gray ridges and creases along the lobes: the curled margin's inner side used to cross itself at the lobe's shoulders, and the surface folded over there.`,
      `A sharp Lobe Bend no longer leaves little prongs of margin at the sinuses when the margins are curled or bent: the fold stays crisp across the flat of each lobe and softens where the margins roll.`,
      `The frosted layer of the Hoya Collection title stays exactly on its letters: it no longer stretches when the box changes height, and follows the title whenever either one changes size.`,
      `The hybrid visual's flowers, the favicon and the credit card's pattern take the redrawn flower: the star cut out of its middle is larger, its five petals pointing at the notches between the lobes. The public site's icon files (favicon.svg, .ico, the PNGs, the touch icon and Safari's mask icon) are made from the same drawing.`,
      `The No Scent Data picture has smooth edges: its outline is drawn several times a fraction of a pixel apart and averaged, and the colors along its rim blend instead of breaking into dashes.`,
      `Saved pictures are drawn with an even level of detail: the umbel at 1440 px (was 720) and the single flower at 1040 px (was 520), so a flower in the umbel is about as finely drawn as one on its own or in the header, and all of them get shadows twice as fine. Every hoya's pictures are redrawn.`,
      `The corolla's Throat has three new sliders. Throat Size sets how far out it reaches, Throat Shape takes it from round to five lobes that line up with the corolla's own and follow their outline, and Throat Softness sets how gently its color runs into the rest. The corolla's own gradient is left as it is.`,
      `With Umbel on the Stem, leaves that would run into the flowers swing aside on their petioles, just enough for the umbel to fit, as on the plant. Leaves that don't touch it stay where they are.`,
      `Aerial Roots grow from every node of the stem, not only the first; on younger nodes they are shorter and finer, as the leaves are.`,
      `Even the clearest corona is solid now: whatever is behind it (petals, pedicels, stems and other coronas) is softened, bent and tinted as it passes through, and never shows through sharp. A clear lobe is brighter over a petal and deeper over a gap, with an inner glow and brighter edges. Pedicels and the stalk are shaded and shadowed by the same rule as the flower.`,
      `In dark mode the open scent, origin and hybrid cards are only a touch lighter than the closed card, instead of a clear step.`,
      `The origin card grows to its full height from the start of its opening again, along with its flip. Its title and places still come in after the globe.`,
      `The Documentation has an Evolution section: a timeline of how the site and its flowers looked since the first public version. Its pictures open large.`,
      `In the flower builder's cards that fold, the outlines of buttons and segmented controls are no longer cut off at the sides.`,
      `The corolla's veins look more natural. They keep their course but wander off it a little, thin out and swell where they meet, and some stretches run paler (Irregularity). Their color also seeps into the petal around them in uneven clouds, densest where veins crowd (Cloudiness). Both can be turned down to 0.`,
      `In the flower builder, a card with a switch stays open when its main slider goes down to 0; only the switch turns it off.`,
      `The leaves have new veins, studied on real leaves. They form one web: walls that meet in soft junctions, with cells that get smaller toward the margin, and they follow the whole leaf, basal lobes included. In the flower builder's Leaves, the Veins tab has one set of controls for every kind of leaf: Origin goes from side veins off the central vein to strong veins from the base, Closing from open veins to a closed web, and Main Veins, Side Veins, Spread, Cell Size, Angle, Departure, Curve and separate widths for main and small veins shape the rest. Pillowing now swells between the new cells' walls.`,
      `Every hoya starts from its old vein settings, translated, and those stay saved. Imbricata Maxima keeps its own veins, controls and round leaves, exactly as they were. The saved pictures change the next time a hoya is saved or its pictures are redrawn.`,
      `The hairs on leaves take the shade of the blade they grow on, so they no longer show as bright specks along a leaf's shaded edge.`,
      `Published to the public site on Dec 31 with everything above: every hoya's pictures are the ones drawn on the GPU for the new flowers, leaves and veins, and their name shadows were baked again. Verticillata, Sarawak, Surigaoensis, Pimenteliana, Thomsonii and Forbesii have new flower or corona shapes, and many more designs were updated. The flower builder and the documentation stay off the public site; the Overview and its size dome stay on.`]]
```

The pictures came from `#deploy-export` in Leo's Chrome: four zips of the stored GPU pictures. He approves each download himself.
Unzip only those four: the workspace's uploads folder can still hold an older deploy's zips under other numbers, and they overwrite the new pictures.
The software bake is no longer a practical fallback: one hoya takes over five minutes.
