"""Turn the Hoya Collection artifact's index.html into the lighter published page.

  python3 build.py <artifact index.html> <saved designs .json> <out index.html> <renders dir> [--keep-builder]
                   [--plants plants.json]

--plants writes the hoyas added or edited in the artifact (its "plants" collection, as {id: data}) into the page, and
hybrids' glass pictures are read from renders/hybrid-<key>-pin/full.webp (drawn by bake_renders.py --glass).

With --keep-builder the flower builder (#build, #build-<plant>) stays, with its 3D renderer and reference photos
(copy the artifact's photos/ to the repo root). With no database on the live site it can't save; the artifact
already says so in the builder ("Saving isn't available in this view").

The artifact already shows pictures rather than live 3D. For the published site this:
- reads every picture from renders/ (drawn by bake_renders.py from the saved designs), never from the artifact's
  own storage (/_blob/...), which GitHub Pages can't reach; the address carries a version made from the pictures
  themselves, so a browser's stored copy is never mistaken for a changed picture;
- without --keep-builder: makes the flower builder unreachable (route and links) and removes the 3D renderer, the
  flat fallback drawing and the reference-photo list;
- draws the shadow behind the name from a baked shade per plant plus a shared grain (bake_shadows.py), in place of
  the expensive #nu-shadow SVG filter;
- writes the saved designs and the soil drawing into the page, and works out each plant's design (and accent) once.
Every cut checks its markers, so a changed artifact fails loudly instead of building a broken page.
"""
import re, glob, hashlib, json, os, sys

argv = sys.argv[1:]
KEEP_BUILDER = "--keep-builder" in argv
KEEP_NOTES = "--drop-notes" not in argv   # Dec 10: the Overview page (#notes) stays on the site by default; --drop-notes leaves it out
KEEP_RENDERER = "--drop-notes" not in argv and "--drop-renderer" not in argv   # the 3D renderer stays for the Overview's Flower Sizes dome (the builder still goes)   # the Overview page (#notes) is left out unless asked for
if KEEP_BUILDER: argv.remove("--keep-builder")
plants_json = None
if "--plants" in argv: i = argv.index("--plants"); plants_json = argv[i + 1]; del argv[i:i + 2]
src, designs, dst, renders = argv[0:4]
h = open(src, encoding="utf-8").read()

def cut(start, end, repl="", keep_end=True):
    global h
    i = h.find(start); assert i >= 0, f"start marker not found: {start[:60]!r}"
    j = h.find(end, i); assert j >= 0, f"end marker not found: {end[:60]!r}"
    h = h[:i] + repl + (h[j:] if keep_end else h[j + len(end):])

def sub(old, new, count=1):
    global h
    n = h.count(old); assert n == count, f"expected {count}x, found {n}x: {old[:70]!r}"
    h = h.replace(old, new)

def drop_line(marker):
    global h
    i = h.find(marker); assert i >= 0, f"line not found: {marker[:60]!r}"
    h = h[:h.rfind("\n", 0, i) + 1] + h[h.find("\n", i) + 1:]

# the pictures' version: a short fingerprint of every picture in renders/
fp = hashlib.sha256()
for f in sorted(glob.glob(os.path.join(renders, "*"))):
    fp.update(os.path.basename(f).encode()); fp.update(open(f, "rb").read())
V = fp.hexdigest()[:8]

# 1. the 3D renderer, the flat fallback drawing, the builder and the database
if not KEEP_BUILDER:
    if not KEEP_RENDERER: cut("const F3D = (() => {", "\n})();\n", "\n", keep_end=False)   # to the first IIFE close at column 0
    cut("/* Even spacing over the dome", "/* umbels are shown as 3D stills.")
    # a design saved before the new corona and stem models is converted on its way into the 3D renderer; the site
    # only reads its colors, so without the renderer the conversion is skipped
    if "Object.assign(out, F3D.cvFromOld(out))" in h:
        sub("Object.assign(out, F3D.cvFromOld(out))", '(typeof F3D !== "undefined" && Object.assign(out, F3D.cvFromOld(out)))')
    if "  else { const O = F3D.leafOutline(out)," in h:
        sub("  else { const O = F3D.leafOutline(out),", '  else if(typeof F3D !== "undefined"){ const O = F3D.leafOutline(out),')
    # the builder's own code stays: the rest of the page now shares much of it (the toast, the hoya menu, steppers, the
    # segmented-control thumb...). It just can't be reached: its route and links go (step 4)
    drop_line("const PHOTOS = ")
    # placeholders that the renderer used to fill in are never made now
    cut("let hydrateRun = 0;\nfunction hydrateUmbels(){", "  requestAnimationFrame(step);\n}\n", "function hydrateUmbels(){}\n", keep_end=False)
    # a picture that can't load is simply left out (the flat drawing that stood in needed the renderer)
    sub('  if(p && el.classList.contains("art") && el.dataset.kind !== "flower" && el.dataset.kind !== "leaf") el.outerHTML = drawSpec(specOf(p), p.name, el.getAttribute("alt") || "", false);\n  else el.remove();',
        '  el.remove();')

# 2. every picture from renders/, versioned by the pictures themselves
# picSrc: every picture from renders/, by the hoya's shipped name (a renamed hoya keeps its files) or, for a hoya added in
# the artifact, its key. Never the artifact's storage (/_blob/...) and never drawn live
PIC_ID = '(typeof baseName === "function" && !p._base ? p._key : slug(typeof baseName === "function" ? baseName(p) : p.name))'
h, n = re.subn(r"function picSrc\(p, kind(?:, live)?\)\{\n.*?\n\}\n", lambda _: "function picSrc(p, kind){\n  return \"renders/\" + " + PIC_ID + " + \"-\" + kind + \".webp?v=\" + RENDERS_V;\n}\n", h, count=1, flags=re.S)
assert n == 1, "picSrc not found"
# the artifact's own version numbers change from time to time, so match any
def resub(pat, new):
    global h
    h, n = re.subn(pat, lambda _: new, h); assert n == 1, f"expected 1x, found {n}x: {pat!r}"
resub(r"RENDERS_V = \d+,", f'RENDERS_V = "{V}",')
resub(r'\("renders/" \+ id \+ "-" \+ k \+ "\.webp\?v=\d+"\)', f'("renders/" + id + "-" + k + ".webp?v={V}")')

# 2b. the early picture preload (in the head) follows renamed hoyas' old addresses too, as the page's own route does
m = re.search(r"const RENAMED = (\{[^}]*\});", h)
if m:
    sub('    var id = location.hash.slice(1); if(!id', '    var id = location.hash.slice(1); id = (' + m.group(1) + ')[id] || id; if(!id')

# 3. the shadow behind the name: the shared grain masked by the plant's baked shade, at the filter's 10%, over the
#    filter's region (150%, centered); it fades in with the umbel. The SVG filter goes.
sub('if(view === "three") return picImg(p, "three", "nu-sh nu-mul", "", true) + picImg(p, "three", "nu-sh nu-ovl", "", true) + picImg(p, "three", "art art3d", label);',
    'if(view === "three"){ const sh = k => `<i class="nu-sh ${k}" aria-hidden="true"><b style="--m:url(renders/${' + PIC_ID + '}-shade.png?v=' + V + ')"></b></i>`;\n'
    '    return sh("nu-mul") + sh("nu-ovl") + picImg(p, "three", "art art3d", label); }')
sub("filter:url(#nu-shadow); -webkit-filter:url(#nu-shadow); ", "")
if KEEP_BUILDER:   # the builder's live hero still draws its shadows as canvases, with the filter; nothing else uses it
    sub(".nu-mul{mix-blend-mode:multiply}", "canvas.nu-sh{filter:url(#nu-shadow); -webkit-filter:url(#nu-shadow)}\n.nu-mul{mix-blend-mode:multiply}")
sub(".nu-mul{mix-blend-mode:multiply}",
    ".nu-sh{opacity:0; transition:opacity .25s var(--ease)}\n"
    ".name-umbel:has(img.art.on) .nu-sh{opacity:1}\n"
    f".nu-sh b{{position:absolute; inset:-25%; opacity:.1; background:url(renders/grain.png?v={V}) 0 0/128px 128px;"
    " -webkit-mask:var(--m) center/100% 100% no-repeat; mask:var(--m) center/100% 100% no-repeat}\n"
    ".nu-mul{mix-blend-mode:multiply}")
if not KEEP_BUILDER:
    cut("<!-- the umbel shadow behind the hoya name", "</filter></svg>\n", keep_end=False)
    assert "#nu-shadow" not in h

# 3b. no design system page and no documentation page: their header links, code, routes and styles go; #design and
#     #docs open the home page (the documentation stays in the artifact only)
if not KEEP_NOTES: cut("/* ===== design system page (#design) ===== */", "</style>")   # the documentation page's styles follow it; the Overview reuses the tile, list and dome styles, so they stay with it
drop_line('id="design-link"')
if 'body[data-page="build"] :is(#design-link, #lang, #builder-link)' in h:   # older header: buttons hidden on the builder page
    if KEEP_BUILDER: sub('body[data-page="build"] :is(#design-link, #lang, #builder-link)', 'body[data-page="build"] :is(#lang, #builder-link)')
    else: drop_line('body[data-page="build"] :is(#design-link, #lang, #builder-link)')
# the public site has no database, so the "pictures may be out of date" toast would show on every visit after 12s
drop_line("this view can't reach the latest saved designs.\", true); }, 12000);")
HAS_DOCS = 'id === "docs"' in h
sub('    if(id === "design"){ B.plant = null; view.innerHTML = renderDesign(); bindDesign(); document.title = "Design system · Hoya Collection"; }\n    else if(',
    '    if(')
sub('id === "design" ? "design" : ', '')
if HAS_DOCS:
    drop_line('id="docs-link"')
    # to the Overview page (#notes), which stays; the studies between (corona, stem) go with the docs
    END = next(e for e in ("/* the credit card at the foot of the Overview (#notes-credit)", "/* the collection's notes (#notes)", "/* hoyas whose names were corrected", "function route(instant){") if e in h)
    DOME_BLOCK = ""
    if KEEP_NOTES and "function sizeDome(" in h:   # the Overview's dome sits inside the documentation's code: carry it over
        i0 = h.index("/* the hoyas with a known flower width"); DOME_BLOCK = h[i0:h.index("function bindDocs(){")]
    cut("/* ---------- design system (#design)", END)
    if DOME_BLOCK:   # the dome's current picture (the artifact keeps it in its own storage) in place of the old one written into the page
        dome = os.path.join(sys.argv[4] if len(sys.argv) > 4 else "renders", "overview-dome.webp")
        if not os.path.exists(dome): sys.exit("renders/overview-dome.webp is missing: save the asset named in the flowers collection's overview-dome document there")
        import hashlib as _hl
        from PIL import Image as _Im
        w_, h_ = _Im.open(dome).size; v_ = _hl.sha256(open(dome, "rb").read()).hexdigest()[:8]
        DOME_BLOCK, n_ = re.subn(r'const DOME_PIC = "data:image/webp;base64,[^"]*"', f'const DOME_PIC = "renders/overview-dome.webp?v={v_}"', DOME_BLOCK)
        if n_ != 1: sys.exit("DOME_PIC marker not found")
        DOME_BLOCK, n_ = re.subn(r'DOME_WH = \[\d+, ?\d+\]', f'DOME_WH = [{w_}, {h_}]', DOME_BLOCK)
        if n_ != 1: sys.exit("DOME_WH marker not found")
        assert END in h; h = h.replace(END, DOME_BLOCK + END, 1)
    sub('    if(id === "docs"){ B.plant = null; view.innerHTML = renderDocs(); bindDocs(); document.title = "Documentation · Hoya Collection"; }\n    else if(',
        '    if(')
    sub('id === "docs" ? "docs" : ', '')
else:
    cut("/* ---------- design system (#design)", "function route(instant){")
# the corona study (#corona) is a design study for the artifact only: its route goes, so #corona opens the home page
if 'id === "corona"' in h and "renderCorona" in h:
    sub('    if(id === "corona"){ B.plant = null; view.innerHTML = renderCorona(); bindCorona(); document.title = "Corona Study · Hoya Collection"; }\n    else if(',
        '    if(')
    sub('id === "corona" ? "corona" : ', '')
# the stem study (#stem) likewise stays in the artifact
if 'id === "stem"' in h and "renderStem" in h:
    sub('    if(id === "stem"){ B.plant = null; view.innerHTML = renderStem(); bindStem(); document.title = "Stem Study · Hoya Collection"; }\n    else if(',
        '    if(')
    sub('id === "stem" ? "stem" : ', '')
# the Overview page (#notes) is left out (Leo, Dec 8): its route, its code, the Overview button on the home page and the
# About the Soil button on each hoya's Care card (it opened #notes-soil) go, so #notes opens the home page
if not KEEP_NOTES and "function renderNotes(" in h:
    NOTES_ROUTE = 'if(id === "notes" || id.startsWith("notes-")){ B.plant = null; view.innerHTML = renderNotes(); bindNotes(id === "notes" ? null : id); document.title = "Overview · Hoya Collection"; }\n'
    if "    else " + NOTES_ROUTE in h: sub("    else " + NOTES_ROUTE, "")
    else: sub("    " + NOTES_ROUTE + "    else if(", "    if(")   # the first line of the route
    sub('(id === "notes" || id.startsWith("notes-")) ? "notes" : ', '')
    cut("/* the collection's notes (#notes)", "/* hoyas whose names were corrected" if "/* hoyas whose names were corrected" in h else "function route(instant){")
    sub('\n        <a class="btn ctl-overview" href="#notes">${sf("journal")}<span>Overview</span></a>', '')
    # the Care card's "soil mix" pill links to #notes-soil (Dec 9 artifact); without the Overview it is plain text
    if 'class="btn btn-sm care-soil-btn"' in h: sub('<a class="btn btn-sm care-soil-btn" href="#notes-soil">${sf("soil")}<span>About the Soil</span></a>', '')
    sub('const soilPill = t => `<a class="soil-pill" href="#notes-soil">${sf("soil")}${t}</a>`;', 'const soilPill = t => t;')
    for gone in ("renderNotes", "bindNotes", 'href="#notes'):
        assert gone not in h, f"Overview still referenced: {gone}"
# the Loader Study (#loaders, Dec 9) is a study page like the Corona and Stem studies: left out, so #loaders opens the home page
if "view.innerHTML = renderLoaders()" in h:
    sub('if(id === "loaders"){ B.plant = null; view.innerHTML = renderLoaders();', 'if(false){ B.plant = null; view.innerHTML = renderLoaders();')   # its route can't run: #loaders opens the home page
    sub('id === "loaders" ? "loaders" : ', '')
# Dec 10: the All / Alive / Lost filter on the home page is left out of the site; every hoya always shows
# (the filter row, its counts and the saved status filter that could otherwise hide hoyas with no way to clear it)
if 'aria-label="Filter by status"' in h:
    i = h.index('<div class="seg seg-slide" role="group" aria-label="Filter by status">')
    j = h.index("</div>", i) + len("</div>")
    k = h.index("\n", j) + 1
    h = h[:h.rfind("\n", 0, i) + 1] + h[k:]
    sub('(state.status==="all" || p.status===state.status) &&', 'true &&')
for gone in ("renderDesign", "bindDesign", "dsValues", 'href="#design"', "design-link", "renderDocs", "bindDocs", "docs-link", 'href="#docs"'):
    assert gone not in h, f"design system or documentation still referenced: {gone}"

# 4. routing: no builder page; old builder links open the plant (or the home page)
if not KEEP_BUILDER:
    BUILD_ROUTE = 'if(id === "build" || id.startsWith("build-")){ if(!(B.plant && document.getElementById("builder"))) B.section = null;   /* the builder always opens on Flower, Corolla Shape; moving between hoyas inside it keeps the tab */\n      const bp = builderPlant(id); view.innerHTML = renderBuilder(bp); bindBuilder(bp); barToBuilder(); document.title = "Flower builder · " + bp.name; }\n    else '   # Dec 14: the builder's route now keeps its tab between hoyas (two lines)
    if "    else " + BUILD_ROUTE in h: sub("    else " + BUILD_ROUTE, "    else ")   # after another page's line
    else: sub("    " + BUILD_ROUTE, "    ")                                           # the first line of the route
    sub('  const id = location.hash.slice(1), p = DATA.find(x => slug(x.name) === id);',
        '  if(/^#build/.test(location.hash)){ history.replaceState(null, "", "#" + location.hash.slice(1).replace(/^build-?/, "")); }\n'
        '  const id = location.hash.slice(1), p = DATA.find(x => slug(x.name) === id);')
    drop_line('document.getElementById("builder-link")')
    drop_line('id="builder-link"')

# 4b. the header's Tools menu: only the pages still published stay in it, and it goes when none is left
if 'id="tools"' in h:
    left = [n for n, on in (("flower builder", KEEP_BUILDER), ("documentation", 'id="docs-link"' in h)) if on]
    if not left and 'data-cards="classic"' in h:
        # only the card layouts are left: no line above them
        sub('`<div class="pop-sep" role="separator"></div>\n      <button', '`<button')
    if 'data-cards="classic"' in h: left.append("card layout")   # Classic Cards / Poster Cards stay in the menu
    if left:
        label = " and ".join(left); label = label[0].upper() + label[1:]
        h, n = re.subn(r'aria-label="[^"]*" title="[^"]*"(?=><svg class="sf" data-icon="tools")', lambda _: f'aria-label="{label}" title="{label}"', h)
        assert n == 1, "Tools menu button not found"
    else:
        cut('      <div class="pop pop-tools" id="tools">', '          </div></div></div>\n      </div>\n', keep_end=False)

# 5. saved designs written into the page (without the artifact's picture ids), and each plant worked out once
ov = {d["plant"]: {k: v for k, v in d.items() if k != "images"} for d in json.load(open(designs, encoding="utf-8"))}
sub("let OVERRIDES = {};", "let OVERRIDES = " + json.dumps(ov, separators=(",", ":"), ensure_ascii=False) + ";")
h, n = re.subn(r"function specOf\(p\)\{ const sp = savedSpec\(p\); if\(!sp\.accentManual\) sp\.accent = (autoAccent\(sp, COLORS\[[^\]]+\]\)); return sp; \}",
    lambda m: "const SPEC_MEMO = new Map();\n"
              "function specOf(p){ let sp = SPEC_MEMO.get(p.name); if(!sp){ sp = savedSpec(p); if(!sp.accentManual) sp.accent = " + m.group(1)
              + "; SPEC_MEMO.set(p.name, sp); } return Object.assign({}, sp); }", h)
assert n == 1, "specOf not found"

# 5b. hoyas added or edited in the artifact, written into the page (the live site has no database to read them from),
#     and each hybrid's two glass pictures from renders/
if plants_json:
    docs = json.load(open(plants_json, encoding="utf-8"))
    sub('let PLANT_DOCS = {};\ntry{ PLANT_DOCS = JSON.parse(localStorage.getItem("hoya-plants") || "{}") || {}; }catch(e){}',
        "let PLANT_DOCS = " + json.dumps(docs, separators=(",", ":"), ensure_ascii=False) + ";")
if "function hybridPicOf(p, mode){" in h:
    sub('  return h && h.key === hybridPicKey(p) && h[mode] ? "/_blob/" + h[mode] : null;',
        '  return p && p.hybrid ? "renders/hybrid-" + p._key + "-" + mode + ".webp?v=' + V + '" : null;')
    for key in re.findall(r"hybrid-([a-z0-9-]+)-pin\.webp", " ".join(os.listdir(renders))):
        assert os.path.exists(os.path.join(renders, f"hybrid-{key}-full.webp")), f"hybrid {key}: full picture missing"

for gone in (("return \"/_blob/\"",) if KEEP_BUILDER else ("renderBuilder(bp)", "builder-link", "return \"/_blob/\"")):
    assert gone not in h.replace("F3D.stillOf(sp, name", ""), f"still referenced: {gone}"
assert '"/_blob/" + h[mode]' not in h
# the favicon: on the site the icons are real files at the root (Safari reads touch and mask icons best as files)
_links = re.findall(r'<link rel="(?:icon|apple-touch-icon|mask-icon|manifest)"[^>]*>[^\n]*\n', h)
if _links and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(dst)), "favicon.svg")):
    _i = h.find(_links[0]); _j = h.find(_links[-1]) + len(_links[-1])
    h = h[:_i] + '<link rel="icon" href="favicon.ico" sizes="any">   <!-- the favicon: the hoya flower in a strong green on a transparent background; the color stands out on light and dark tab bars, so Safari shows it as it is -->\n<link rel="icon" type="image/svg+xml" href="favicon.svg">\n<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">\n<link rel="icon" type="image/png" sizes="192x192" href="favicon-192.png">\n<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">\n<link rel="mask-icon" href="safari-pinned-tab.svg" color="#A7CC00">\n<link rel="manifest" href="site.webmanifest">\n' + h[_j:]
# translations of old changelog lines that carry Leo's full name: the credit card just says Leo, and the changelog isn't on the site
if not KEEP_BUILDER: h = re.sub(r'\n "[^"\n]*Leonardo Sansonovicz[^"\n]*": "[^"\n]*",', "", h); assert "Sansonovicz" not in h, "full name still on the page"
open(dst, "w", encoding="utf-8").write(h)

# 6. the soil drawing: the same for every plant (a fixed seed) but slow to place grain by grain, so it is drawn once
#    here and written into the page
import functools, http.server, threading
from playwright.sync_api import sync_playwright
Hd = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.dirname(os.path.abspath(dst))); Hd.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Hd); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page()
    pg.goto(f"http://127.0.0.1:{srv.server_port}/{os.path.basename(dst)}#"); pg.wait_for_function("typeof soilPot === 'function'")
    soil = pg.evaluate("() => { SOIL_SVG = ''; return soilPot(); }"); b.close()
srv.shutdown()
assert soil.startswith("<svg"), "soil drawing failed"
sub('let SOIL_SVG = "";', "let SOIL_SVG = " + json.dumps(soil, ensure_ascii=False) + ";")
open(dst, "w", encoding="utf-8").write(h)
print(f"{len(open(src, encoding='utf-8').read())//1024} KB -> {len(h)//1024} KB, pictures v{V}")
