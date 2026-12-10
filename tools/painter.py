#!/usr/bin/env python3
"""painter: after each council session, a separate painter (not a council member) paints the session as a
hand-written SVG. Never an image-generation model or service. Ported from the court painter of
jpcpais01/AGI-Trading-Bot (prompts/council.md "The Sketch artist", desk/session.py), adapted to Ouroboros.

  painter.py brief SESSION     print a fresh ART DIRECTION (medium, scene metaphor, palette, composition, light) that
                               avoids the recent ones (council/paintings/styles.jsonl), the recent paintings to look at,
                               and the painter's DEADLINE. Starts the clock. Idempotent until the painting is filed.
  painter.py preview SESSION   render the work in progress: whole picture, four 2x zoomed quadrants, every face tagged
                               class="face" at 4x on one sheet, and a text check (clipped / overlapping labels).
  painter.py time [SESSION]    time left before the deadline.
  painter.py wait SESSION      wait until painting.json says "done": true or the deadline passes, then file it.
  painter.py file SESSION      file now: SVG -> council/paintings/<stamp>-<session>.svg (git), JPEG -> the shared
                               project folder, and a line in council/paintings/styles.jsonl (so the next one differs).

The painter's working files live in the session folder: painting.svg and painting.json
({"title": ..., "caption": ..., "medium": ..., "done": false}).
"""
import json, os, random, shutil, subprocess, sys, tempfile, time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESS = ROOT / "council" / "sessions"
PAINTINGS = ROOT / "council" / "paintings"
STYLE_LOG = PAINTINGS / "styles.jsonl"
SHARED = Path(os.environ.get("OUROBOROS_PAINTINGS_SHARED") or "/mnt/project-files/ouroboros-paintings")
REPO_URL = os.environ.get("OUROBOROS_REPO_URL") or "https://github.com/jpcpais01/Ouroboros/blob/claude/project-thread-0tvbyb"
PAINTER_BUDGET_MIN = int(os.environ.get("OUROBOROS_PAINTER_MIN") or 40)

# ------------------------------------------------------------------ art direction pools
SCENES = [
    "an expedition across an unmapped continent whose coastline is the problem's boundary",
    "a cathedral being built stone by stone, each stone a lemma, one keystone still missing",
    "a lighthouse keeper's night: the conjecture is the ship in the fog",
    "a heist in a vault of locked theorems, the council cracking the combination",
    "an alchemist's laboratory where failed attempts are distilled into the one that works",
    "a mountain ascent, roped together, the summit the theorem, crevasses the gaps",
    "a starship bridge where the council navigates a nebula of equations",
    "a chess game against a vast faceless opponent called the Problem",
    "a courtroom: the conjecture in the dock, the Skeptic cross-examining, the Lean compiler as the clerk",
    "an orchestra: the Architect conducts, each member an instrument, the proof is the score",
    "a deep-sea dive past monsters of divergence to a treasure chest of closed forms",
    "a medieval siege of a castle whose walls are unsolved goals",
    "an observatory where the council reads constellations that are commutative diagrams",
    "an archaeological dig unearthing a buried identity like a fossil",
    "a forge where the Craftsman hammers a red-hot calculation into shape",
    "a great library at night, the Scholar on a ladder, a forgotten paper glowing on a shelf",
    "a map room: the Architect pins the established, the open, and the dead ends on a wall-sized chart",
    "a duel at dawn between the bold conjecture and the counterexample",
    "a ship crossing an ocean, the serpent Ouroboros circling the horizon",
    "a garden of forking paths, dead ends marked with lanterns as maps",
    "a clockmaker's workshop where every gear is a lemma and one escapement is missing",
    "a dragon hunt for the elusive constant (a factor of 2? of pi?)",
    "a banquet where refuted ideas are carried out on silver platters, and one returns transformed",
    "a bridge being built from two banks (two fields of mathematics) that must meet in the middle",
    "mission control at a launch: countdown to the compiler's verdict",
    "a circus big top: a tightrope walk across an unproven step, the Skeptic holding the net",
    "a caravan crossing a desert of failed attempts toward an oasis of simplicity",
    "a cartographer's ship charting a strange coastline where two fields of mathematics touch",
]
MEDIA = [
    "Renaissance fresco on a cracked chapel ceiling", "Japanese ukiyo-e woodblock print (Hokusai-like waves, flat colour)",
    "Art Nouveau poster (Mucha-style ornamental frames, flowing hair)", "Soviet constructivist propaganda poster",
    "Baroque oil painting with Caravaggio chiaroscuro", "stained-glass cathedral window with lead lines",
    "1950s pulp sci-fi magazine cover", "Byzantine gold-leaf mosaic", "Bauhaus geometric abstraction",
    "Van Gogh impasto swirls and starry skies", "Egyptian tomb wall painting in profile",
    "Medieval illuminated manuscript with gold margins and marginalia monsters", "synthwave neon 80s poster",
    "Ming-dynasty ink-wash scroll landscape", "Pop Art comic panel with Ben-Day dots (Lichtenstein-like)",
    "Aztec codex glyph panel", "Persian miniature with patterned carpets and towers", "Art Deco skyscraper poster",
    "Hieronymus Bosch-like crowded surreal panorama", "Dalí-like surrealist desert with melting clocks",
    "Greek black-figure amphora frieze", "Moebius-style ligne-claire sci-fi landscape",
    "Turner-like stormy romantic seascape", "Mexican muralism (Rivera-like), monumental workers and machines",
    "papercut layered shadow-box diorama", "Klimt golden mosaic portrait", "Studio-Ghibli-like watercolour vista",
    # media that carry their own captions (they make the story explicit by nature)
    "Bayeux-tapestry-like embroidered panorama with stitched Latin captions",
    "Hogarth-like satirical engraving with numbered characters and a printed key",
    "Victorian Punch-magazine political cartoon with labelled figures and a caption line",
    "Daumier-like lithograph caricature of a learned academy",
    "Mexican Lotería card set: three titled cards, one per act of the day",
    "tarot card triptych, each card titled and numbered",
    "Leonardo-like notebook page: sepia studies with handwritten annotations",
    "vintage patent drawing with numbered callouts and a parts list",
    "naturalist's field plate: the council as specimens with Latin labels",
    "detective's corkboard: photos, red string, pinned notes",
    # more movements and crafts
    "Dutch Golden Age group portrait (Night-Watch-like torchlight)", "Italian Futurist motion painting (speed lines)",
    "Cubist fractured portrait (Picasso-like)", "German Expressionist woodcut, jagged and stark",
    "Fauvist wild-colour landscape", "Norman-Rockwell-like magazine cover", "WPA national-park travel poster",
    "Polish film-poster school, surreal and painterly", "Saul-Bass-like flat cut-paper film poster",
    "1930s rubber-hose cartoon (bendy limbs, pie-cut eyes)", "isometric pixel-art diorama",
    "claymation film still (plasticine texture, thumbprints)", "Wes-Anderson-like symmetrical pastel diorama",
    "risograph zine print with misregistered colour layers", "Edward-Gorey-like pen-and-ink cross-hatching",
    "Palekh lacquer miniature (gold on black)", "Ottoman miniature with flat perspective and gold sky",
    "kintsugi ink painting: sumi-e brushwork with gold-repaired cracks", "Blue-Note-like jazz record cover",
    "Portuguese azulejo tile panel in cobalt blue and white",
]

PALETTES = ["midnight blue and molten gold", "blood orange and teal", "jade, ivory and cinnabar red",
            "neon magenta and electric cyan on black", "sepia and verdigris", "ultramarine and saffron",
            "storm grey with a single crimson accent", "pastel dawn pinks and lilacs", "emerald and copper",
            "black, white and one acid yellow", "earth ochres and lapis", "deep violet and silver",
            "cobalt and bone white", "rust, mustard and olive", "candy pastels with a black outline",
            "charcoal and gold leaf", "sea-glass greens and coral", "infrared reds and night blues"]
COMPOSITIONS = ["dramatic low-angle hero shot", "vast panorama with tiny figures", "tight close-up triptych",
                "symmetrical altarpiece", "diagonal action composition", "bird's-eye view", "circular mandala",
                "silhouettes against a giant light source", "frieze: a single procession left to right",
                "split screen: before and after", "worm's-eye view up a staircase", "keyhole / vignette frame",
                "comic strip of three panels", "deep corridor with one-point perspective"]
LIGHTS = ["golden hour", "moonlight", "lightning storm", "candlelight", "neon rain", "noon glare",
          "aurora", "fog at dawn", "firelight", "eclipse", "spotlight in darkness", "underwater shafts of light"]

_RENDER_JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [svg, out] = process.argv.slice(1);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto('file://' + svg);
  const el = await p.$('svg');
  const jpg = /\.jpe?g$/i.test(out);
  await (el || p).screenshot(jpg ? { path: out, type: 'jpeg', quality: 92 } : { path: out });
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""



_PREVIEW_JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [svg, out] = process.argv.slice(1);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + svg);
  await p.screenshot({ path: out + '.png' });
  // 2x zoomed quadrants (with overlap) so small faults are visible
  const q = [[0, 0], [700, 0], [0, 450], [700, 450]];
  const z = await chromium.launch();
  const pz = await z.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  await pz.goto('file://' + svg);
  for (let i = 0; i < 4; i++)
    await pz.screenshot({ path: `${out}-zoom${i + 1}.png`, clip: { x: q[i][0], y: q[i][1], width: 900, height: 550 } });
  // text check: clipped by the canvas, overlapping other text, or drawn across an icon. Overlaps are confirmed on
  // each glyph's cell (getExtentOfChar), not only the element's box: text on a path (a ring inscription) has a box as
  // big as its arc, which flagged labels the arc never touched.
  const issues = await p.evaluate(() => {
    const root = document.querySelector('svg'); const vb = root.viewBox.baseVal;
    const W = vb && vb.width ? vb.width : 1600, H = vb && vb.height ? vb.height : 1000;
    const sx = 1600 / W, sy = 1000 / H;
    const box = (r) => ({ x: r.x / sx, y: r.y / sy, w: r.width / sx, h: r.height / sy });
    // how far two boxes overlap: the smaller of the two overlaps (x and y); > 4 means both are past 4
    const ov = (a, c) => Math.min(Math.min(a.x + a.w, c.x + c.w) - Math.max(a.x, c.x),
                                  Math.min(a.y + a.h, c.y + c.h) - Math.max(a.y, c.y));
    const cells = (it) => {  // each glyph's cell on the canvas (its whole box when the browser gives none)
      if (it.cells) return it.cells;
      const out = []; const m = it.t.getScreenCTM(); let n = 0;
      try { n = it.t.getNumberOfChars(); } catch (_) { n = 0; }
      for (let i = 0; i < n && m; i++) {
        let e; try { e = it.t.getExtentOfChar(i); } catch (_) { continue; }
        const xs = [], ys = [];
        for (const [x, y] of [[e.x, e.y], [e.x + e.width, e.y], [e.x, e.y + e.height], [e.x + e.width, e.y + e.height]]) {
          xs.push(m.a * x + m.c * y + m.e); ys.push(m.b * x + m.d * y + m.f);
        }
        out.push(box({ x: Math.min(...xs), y: Math.min(...ys), width: Math.max(...xs) - Math.min(...xs), height: Math.max(...ys) - Math.min(...ys) }));
      }
      return (it.cells = out.length ? out : [it.bx]);
    };
    const touches = (it, c) => cells(it).some(g => ov(g, c) > 4);
    const out = [], texts = [];
    for (const t of root.querySelectorAll('text')) {
      const s = (t.textContent || '').trim(); if (!s) continue;
      const bx = box(t.getBoundingClientRect());
      if (bx.w === 0) out.push(`text "${s}" renders empty (font/visibility?)`);
      if (bx.x < 0 || bx.y < 0 || bx.x + bx.w > W || bx.y + bx.h > H) out.push(`text "${s}" is clipped by the canvas edge`);
      texts.push({ t, s, bx });
    }
    for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
      const a = texts[i], c = texts[j];
      if (ov(a.bx, c.bx) > 4 && cells(c).some(g => touches(a, g))) out.push(`text "${a.s}" overlaps text "${c.s}"`);
    }
    // a label drawn across an icon stamped with <use> (a padlock, a coin, a candle) is a fault too (Dec 6: "9 near
    // misses in sight" ran through three padlocks and this check said OK). A stamp the label sits inside (a banner)
    // or one far bigger than the label (a background) is not.
    const icons = [];
    for (const u of root.querySelectorAll('use')) {
      const r = u.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) icons.push({ ...box(r), id: ((u.href && u.href.baseVal) || '').replace(/^#/, '') });
    }
    for (const a of texts) for (const c of icons) {
      const b = a.bx;
      if (c.w * c.h > 6 * b.w * b.h) continue;
      if (c.x <= b.x + 2 && c.y <= b.y + 2 && c.x + c.w >= b.x + b.w - 2 && c.y + c.h >= b.y + b.h - 2) continue;
      if (ov(b, c) > 4 && touches(a, c)) {
        out.push(`text "${a.s}" runs across a drawn icon (${c.id || 'a <use>'} at ${Math.round(c.x)},${Math.round(c.y)}): move one`);
        break;
      }
    }
    return out;
  });
  // faces: every group the painter tagged class="face" (or data-face="name"), at 4x on one contact sheet, because
  // at 1-2x a face is a few dozen pixels and a misdrawn one (a profile with two eyes) slips through
  const faces = await p.evaluate(() => {
    const out = [];
    for (const el of document.querySelectorAll('svg .face, svg [data-face]')) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) out.push({ x: r.x, y: r.y, w: r.width, h: r.height, name: el.getAttribute('data-face') || el.id || '' });
    }
    return out;
  });
  if (faces.length) {
    const pf = await z.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 4 });
    await pf.goto('file://' + svg);
    const shots = [];
    for (const f of faces.slice(0, 16)) {
      const pad = Math.max(f.w, f.h) * 0.2;
      const x = Math.max(0, f.x - pad), y = Math.max(0, f.y - pad);
      const w = Math.min(1600 - x, f.w + 2 * pad), h = Math.min(1000 - y, f.h + 2 * pad);
      if (w < 1 || h < 1) continue;
      const buf = await pf.screenshot({ clip: { x, y, width: w, height: h } });
      shots.push({ src: 'data:image/png;base64,' + buf.toString('base64'), name: f.name.replace(/[<>&"]/g, '') });
    }
    const sheet = await z.newPage({ viewport: { width: 1600, height: 400 }, deviceScaleFactor: 1 });
    await sheet.setContent('<body style="margin:0;background:#222;display:flex;flex-wrap:wrap;gap:8px;padding:8px">' +
      shots.map(s => `<figure style="margin:0;color:#ddd;font:14px sans-serif"><img src="${s.src}" style="height:360px;display:block">` +
        `<figcaption>${s.name}</figcaption></figure>`).join('') + '</body>');
    await sheet.screenshot({ path: out + '-faces.png', fullPage: true });
  }
  console.log(JSON.stringify({ issues, faces: faces.length }));
  await z.close(); await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""


WILDCARD = ("WILDCARD: invent a medium or art movement this series has never used (none of the recent ones "
            "below) and commit to it fully; report its name as the medium in painting.json")
WILDCARD_ODDS = 0.2
_MEDIUM_STOP = {"print", "painting", "style", "with", "and", "the", "like", "flat", "colour", "color", "poster",
                "drawing", "art", "of", "in", "as", "a"}


def sdir(session):
    d = SESS / session
    if not d.exists():
        sys.exit(f"no session {session}")
    return d


def src_of(session):
    return sdir(session) / "painting.svg"


def direction_file(session):
    return sdir(session) / ".art_direction.json"


def good(src):
    return src.with_name(src.stem + ".good.svg")


def label(src):
    try:
        d = json.loads(src.with_suffix(".json").read_text())
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _same_medium(a, b):
    words = lambda s: {w.strip("(),.;:'\"").lower() for w in (s or "").split()} - _MEDIUM_STOP
    wa, wb = {w for w in words(a) if len(w) >= 5}, {w for w in words(b) if len(w) >= 5}
    return a == b or len(wa & wb) >= 2


def style_history():
    rows, seen = [], set()
    for log in (STYLE_LOG, SHARED / "styles.jsonl"):
        try:
            for x in log.read_text().splitlines():
                r = json.loads(x)
                if r.get("file") not in seen:
                    seen.add(r.get("file")); rows.append(r)
        except (OSError, ValueError):
            continue
    return sorted(rows, key=lambda r: r.get("file", ""))


def recent_images(n=3):
    imgs = []
    for d in (SHARED, PAINTINGS):
        try:
            imgs += [p for p in d.iterdir() if p.suffix in (".jpg", ".png") and p.name[:8].isdigit()]
        except OSError:
            pass
    return sorted(imgs, key=lambda p: p.name, reverse=True)[:n]


def brief(session):
    df, src = direction_file(session), src_of(session)
    pick = None
    try:
        pick = json.loads(df.read_text())
    except (OSError, ValueError):
        pass
    if pick is None:
        for f in (src, src.with_suffix(".json"), good(src)):
            f.unlink(missing_ok=True)
        rng = random.Random(time.time_ns())
        hist = style_history()

        def fresh(pool, key, n):
            used = [v for r in hist[-n:] for v in (r.get(key), r.get("direction_" + key)) if v]
            if key == "medium":
                return rng.choice([x for x in pool if not any(_same_medium(x, u) for u in used)] or pool)
            return rng.choice([x for x in pool if x not in used] or pool)
        pick = {"medium": WILDCARD if rng.random() < WILDCARD_ODDS else fresh(MEDIA, "medium", 20),
                "scene": fresh(SCENES, "scene", 15), "palette": fresh(PALETTES, "palette", 5),
                "composition": fresh(COMPOSITIONS, "composition", 4), "light": fresh(LIGHTS, "light", 4),
                "deadline": time.time() + PAINTER_BUDGET_MIN * 60}
        df.write_text(json.dumps(pick))
    lines = [f"{k.upper()}: {v}" for k, v in pick.items() if k != "deadline"]
    lines.append("(Treat the scene as a starting metaphor; reinterpret it freely to fit this session's actual story. "
                 "The medium is not optional: commit to it.)")
    recent = [r.get("medium") for r in style_history()[-8:] if r.get("medium")]
    if recent:
        lines.append("RECENT MEDIA (do not echo them): " + "; ".join(recent))
    titles = [r.get("title") for r in style_history()[-8:] if r.get("title")]
    if titles:
        lines.append("RECENT IDEAS (titles; do not repeat the idea): " + "; ".join(titles))
    imgs = recent_images()
    if imgs:
        lines.append("RECENT PAINTINGS (Read them first: yours must look nothing like them, and be better):")
        lines += [f"  {p}" for p in imgs]
    lines.append(f"FILES: write {src.relative_to(ROOT)} and {src.with_suffix('.json').relative_to(ROOT)}")
    lines.append(f"DEADLINE: {time.strftime('%H:%M', time.gmtime(pick['deadline']))} UTC ({PAINTER_BUDGET_MIN} min). "
                 "At that minute whatever is in painting.svg is filed, finished or not.")
    return "\n".join(lines)


def time_left(session):
    try:
        deadline = json.loads(direction_file(session).read_text())["deadline"]
    except (OSError, ValueError, KeyError):
        return "Time: no painting in progress (`painter.py brief SESSION` starts one)"
    left, at = deadline - time.time(), time.strftime("%H:%M", time.gmtime(deadline))
    if left <= 0:
        return f"Time: TIME UP ({at} UTC). Stop now: set \"done\": true in painting.json and reply."
    if left <= 180:
        return f"Time: {left / 60:.0f} min left (deadline {at} UTC). Finish the fix you are on; no new pass."
    return f"Time: {left / 60:.0f} min left (deadline {at} UTC)."


def render(svg, out):
    node = shutil.which("node")
    if not node:
        return False
    try:
        r = subprocess.run([node, "-e", _RENDER_JS, str(svg.resolve()), str(out.resolve())],
                           capture_output=True, text=True, timeout=90)
        return r.returncode == 0 and out.exists()
    except (OSError, subprocess.SubprocessError):
        return False


def preview(session):
    src = src_of(session)
    try:
        ET.parse(src)
    except Exception as e:  # noqa: BLE001
        return f"Preview: SVG does not parse ({type(e).__name__}: {e}); fix it and retry\n{time_left(session)}"
    shutil.copyfile(src, good(src))
    node = shutil.which("node")
    out = Path(tempfile.gettempdir()) / f"ouroboros_painting_{session}"
    Path(f"{out}-faces.png").unlink(missing_ok=True)
    if node:
        try:
            r = subprocess.run([node, "-e", _PREVIEW_JS, str(src.resolve()), str(out)], capture_output=True, text=True,
                               timeout=120)
            if r.returncode == 0:
                res = json.loads((r.stdout.strip().splitlines() or ["[]"])[-1])
                issues, faces = (res, 0) if isinstance(res, list) else (res.get("issues", []), res.get("faces", 0))
                lines = [f"Preview ({src.stat().st_size // 1024} KB SVG). Read ALL of these:", f"  whole picture: {out}.png"]
                lines += [f"  zoom {i} (2x, {q}): {out}-zoom{i}.png" for i, q in
                          enumerate(["top-left", "top-right", "bottom-left", "bottom-right"], 1)]
                lines.append(f"  faces ({faces} at 4x): {out}-faces.png" if faces else
                             '  faces: none tagged. Put class="face" data-face="the Skeptic" on the <g> of each head.')
                lines.append("Text check: " + ("OK" if not issues else f"{len(issues)} problem(s):"))
                lines += [f"  - {x}" for x in issues[:30]]
                return "\n".join(lines) + "\n" + time_left(session)
            return f"Preview: renderer failed: {r.stderr[:500]}\n{time_left(session)}"
        except (OSError, subprocess.SubprocessError, ValueError) as e:
            return f"Preview: renderer error {e}\n{time_left(session)}"
    return "Preview: no headless browser here; check the SVG by reading its code\n" + time_left(session)


def file_painting(session):
    """Validate + file. Never raises: a failed painting must not block the session."""
    try:
        src = src_of(session)
        lab = label(src)
        svg = src
        try:
            root = ET.parse(svg).getroot()
        except (OSError, ET.ParseError):
            svg = good(src)
            root = ET.parse(svg).getroot()
        if not root.tag.endswith("svg"):
            return f"Painting: rejected ({svg} is not an SVG)"
        PAINTINGS.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M", time.gmtime())
        dst = PAINTINGS / f"{stamp}-{session}.svg"
        shutil.copyfile(svg, dst)
        rel = dst.relative_to(ROOT).as_posix()
        lines = [f"Painting SVG (git): {rel}  {REPO_URL}/{rel}"]
        try:
            SHARED.mkdir(parents=True, exist_ok=True); img_dir = SHARED
        except OSError:
            img_dir = Path(tempfile.gettempdir())
        img = img_dir / f"{stamp}-{session}.jpg"
        if render(dst, img):
            lines.insert(0, f"Painting image: {img}")
        else:
            lines.append("Painting image: none (no headless browser); the SVG link shows it")
        entry = {"file": dst.name, "session": session}
        try:
            entry.update({k: v for k, v in json.loads(direction_file(session).read_text()).items() if k != "deadline"})
        except (OSError, ValueError):
            pass
        if lab.get("medium"):
            if entry.get("medium") and entry["medium"] != lab["medium"]:
                entry["direction_medium"] = entry["medium"]
            entry["medium"] = lab["medium"]
        for k in ("title", "caption"):
            if lab.get(k):
                entry[k] = lab[k]
        for log in (STYLE_LOG, SHARED / "styles.jsonl"):
            try:
                with log.open("a") as f:
                    f.write(json.dumps(entry) + "\n")
            except OSError:
                pass
        direction_file(session).unlink(missing_ok=True)
        good(src).unlink(missing_ok=True)
        if lab.get("title") or lab.get("caption"):
            lines.append(f"Caption: {lab.get('title', '')} — {lab.get('caption', '')}")
        return "\n".join(lines)
    except Exception as e:  # noqa: BLE001
        return f"Painting: failed ({type(e).__name__}: {e}); the session stands without it"


def wait(session, poll=10.0):
    try:
        deadline = float(json.loads(direction_file(session).read_text())["deadline"])
    except (OSError, ValueError, KeyError):
        return "Painting: none (no painting in progress)"
    src = src_of(session)
    start = deadline - PAINTER_BUDGET_MIN * 60 - 1
    fresh = lambda p: p.exists() and p.stat().st_mtime >= start
    finished = lambda: fresh(src.with_suffix(".json")) and bool(label(src).get("done"))
    while time.time() < deadline and not finished():
        time.sleep(max(0.05, min(poll, deadline - time.time())))
    if not fresh(src) and not fresh(good(src)):
        return "Painting: none (the painter put no drawing on disk by its deadline)"
    head = "Painter finished in time." if finished() else "Painter cut off at its deadline: filed its latest draft."
    return head + "\n" + file_painting(session)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); return 0
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "time":
        print(time_left(rest[0]) if rest else "usage: painter.py time SESSION"); return 0
    if not rest:
        print(__doc__); return 2
    s = rest[0]
    print({"brief": brief, "preview": preview, "wait": wait, "file": file_painting}[cmd](s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
