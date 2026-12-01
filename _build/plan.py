"""Work out what a deploy has to redraw, by comparing the artifact with what is already deployed.

  python3 plan.py <traced artifact page> <flowers.json> <plants.json> [--save]

Loads the artifact's page in headless Chrome (no drawing), lays the saved designs and hoya records over it the way the
page does, and fingerprints, for every hoya, what its pictures are drawn from: the 3D drawing's version (RENDER_V), its
name and its full design (specOf). For each hybrid it takes the artifact's own picture key (hybridPicKey). It compares
these with _build/deployed.json, the fingerprints of what is live, and prints:

  {"render_v": .., "redraw": [file names of hoyas to redraw], "hybrids": [hybrid keys to redraw],
   "gone": [file names no longer used], "same": n}

With --save it writes the current fingerprints to _build/deployed.json: run it that way once the deploy is pushed.
A hoya's file name is the one the published page asks for: a shipped hoya's shipped name, an added hoya's key.
"""
import functools, hashlib, http.server, json, os, shutil, sys, tempfile, threading
from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:] if a != "--save"]; save = "--save" in sys.argv
src, designs, plants_json = args[:3]
here = os.path.dirname(os.path.abspath(__file__)); manifest = os.path.join(here, "deployed.json")
site = tempfile.mkdtemp(); shutil.copy(src, os.path.join(site, "index.html"))
saved = {d["plant"]: {k: v for k, v in d.items() if k != "images"} for d in json.load(open(designs, encoding="utf-8"))}
docs = json.load(open(plants_json, encoding="utf-8")) if os.path.exists(plants_json) else {}

H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=site); H.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(); pg.goto(f"http://127.0.0.1:{srv.server_port}/index.html")
    pg.wait_for_function("typeof DATA === 'object' && typeof specOf === 'function'", timeout=30000)
    pg.evaluate("o => { OVERRIDES = o; }", saved)
    if docs: pg.evaluate("d => { PLANT_DOCS = d; applyPlants(d); if(typeof SPEC_MEMO !== 'undefined') SPEC_MEMO.clear(); }", docs)
    cur = pg.evaluate("""() => {
      const id = p => typeof baseName === "function" && !p._base ? p._key : slug(typeof baseName === "function" ? baseName(p) : p.name);
      const plants = {}; DATA.forEach(p => plants[id(p)] = JSON.stringify([p.name, specOf(p)]));
      const hybrids = {}; if(typeof hybridPicKey === "function") DATA.filter(p => p.hybrid).forEach(p => hybrids[p._key] = hybridPicKey(p));
      return {render_v: RENDER_V, plants, hybrids}; }""")
    b.close()
srv.shutdown()
cur["plants"] = {k: hashlib.sha256(v.encode()).hexdigest()[:16] for k, v in cur["plants"].items()}

old = json.load(open(manifest)) if os.path.exists(manifest) else {"render_v": None, "plants": {}, "hybrids": {}}
all_new = old.get("render_v") != cur["render_v"]   # the drawing itself changed: every picture differs
redraw = sorted(k for k, v in cur["plants"].items() if all_new or old["plants"].get(k) != v)
hybrids = sorted(k for k, v in cur["hybrids"].items() if old.get("hybrids", {}).get(k) != v)
gone = sorted(set(old["plants"]) - set(cur["plants"]))
print(json.dumps({"render_v": cur["render_v"], "was": old.get("render_v"), "redraw": redraw, "hybrids": hybrids,
                  "gone": gone, "same": len(cur["plants"]) - len(redraw)}))
if save:
    json.dump(cur, open(manifest, "w"), indent=1, sort_keys=True)
    print("saved", manifest)
