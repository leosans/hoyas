"""Render every plant's pictures the way the artifact does, for the published site.

  python3 bake_renders.py <artifact index.html> <saved designs .json> <out dir> [max plants]
                          [--plants plants.json] [--glass <dir with hybrid-glass-*.webp>] [--only a,b,c]

--plants lays the hoyas added or edited in the artifact (its "plants" collection) over the shipped list first, so new
hoyas get pictures too. --glass also draws each hybrid's two glass pictures (hybrid-<key>-pin/full.webp) with the
artifact's own drawHybrid(); it needs the artifact's renders/hybrid-glass-*.webp maps. --only draws just the hoyas
(by file name) and hybrids (by key) that plan.py lists, so unchanged pictures are reused.

The artifact shows pictures, not live 3D: plants without a saved design use the bundled renders/<slug>-<kind>.webp,
and plants with one use pictures uploaded to the artifact's own storage (/_blob/<id>), which the published site can't
reach. So this draws all five kinds for every plant with the artifact's own drawPictures(), from the saved designs,
and the published page reads every picture from renders/. Kinds: front, three (behind the name), flower, leaf, thumb.
"""
import base64, functools, http.server, json, os, shutil, sys, tempfile, threading
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
def opt(name):
    if name in args: i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
plants_json, glass, only = opt("--plants"), opt("--glass"), opt("--only")
only = set(x for x in only.split(",") if x) if only is not None else None   # file names to draw (from plan.py); hybrids too
src, designs, out = args[0:3]
limit = int(args[3]) if len(args) > 3 else None
os.makedirs(out, exist_ok=True)
site = tempfile.mkdtemp()
shutil.copy(src, os.path.join(site, "index.html"))
fonts = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
if os.path.isdir(fonts): shutil.copytree(fonts, os.path.join(site, "fonts"))
if glass: shutil.copytree(glass, os.path.join(site, "renders"))
plant_docs = json.load(open(plants_json, encoding="utf-8")) if plants_json else {}
saved = {d["plant"]: {k: v for k, v in d.items() if k != "images"} for d in json.load(open(designs, encoding="utf-8"))}

H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=site); H.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()

JS_ONE = """async (name) => {
  const p = DATA.find(x => x.name === name), sp = savedSpec(p);
  const blobs = await drawPictures(p.name, sp), out = {};
  for (const k of PIC_KINDS) out[k] = await new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(blobs[k]); });
  return out;
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                           args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    page = b.new_page(); errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"http://127.0.0.1:{srv.server_port}/index.html")
    page.wait_for_function("typeof DATA === 'object' && typeof drawPictures === 'function'", timeout=30000)
    page.evaluate("o => { OVERRIDES = o; }", saved)
    if plant_docs: page.evaluate("d => { PLANT_DOCS = d; applyPlants(d); }", plant_docs)
    # files are named the way the published page asks for them: a shipped hoya by its shipped name, an added one by its key
    plants = page.evaluate("""() => DATA.map(p => ({name: p.name,
      slug: typeof baseName === "function" && !p._base ? p._key : slug(typeof baseName === "function" ? baseName(p) : p.name)}))""")[:limit]
    if only is not None: plants = [p for p in plants if p["slug"] in only]
    for i, p in enumerate(plants):
        r = page.evaluate(JS_ONE, p["name"])
        for kind, url in r.items():
            with open(os.path.join(out, f"{p['slug']}-{kind}.webp"), "wb") as f:
                f.write(base64.b64decode(url.split(",", 1)[1]))
        print(f"{i+1}/{len(plants)} {p['name']}", flush=True)
    if glass:
        hyb = page.evaluate("() => DATA.filter(p => p.hybrid).map(p => p._key)")
        if only is not None: hyb = [k for k in hyb if k in only]
        for key in hyb:
            r = page.evaluate("""async key => { const p = DATA.find(x => x._key === key), colors = hybridHexes(p), out = {};
              for (const mode of ["pin", "full"]){ const b = await drawHybrid(p, mode, colors);
                out[mode] = await new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); }); }
              return out; }""", key)
            for mode, url in r.items():
                with open(os.path.join(out, f"hybrid-{key}-{mode}.webp"), "wb") as f:
                    f.write(base64.b64decode(url.split(",", 1)[1]))
            print("hybrid", key, flush=True)
    print("page errors:", errors)
    b.close()
srv.shutdown()
