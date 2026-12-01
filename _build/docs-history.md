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
