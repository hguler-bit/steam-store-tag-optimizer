#!/usr/bin/env python3
"""Deterministic audit of a Steam store page draft. Stdlib only, self-contained.

Usage:
  audit_steam_page.py [path]        file, or a directory holding ONE page draft
  audit_steam_page.py --text "..."  check one short-description candidate

Input:
  .md/.txt  "## Short Description" and "## Tags" headings, or "Tags: a, b, c"
  .json     short_description / tags / about_the_game keys, or a list of tags
  .html     .game_description_snippet, .app_tag, body markup

Scoring:
  tag_specificity = 100 - 12/diluted Top-5 tag - 10/missing category
      - 2/tag below 15 (max 20) - 5 if over 20 tags. No tags = 0.
  wishlist_readiness = four 25-point pillars, floored at 0: tags = specificity/4;
      the rest lose CRITICAL 15 / HIGH 8 / MEDIUM 4 / LOW 1 per finding.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

LIMIT, HOOK_WINDOW = 300, 120
WALL_CHARS, WALL_LINES = 350, 4
MIN_TAGS, MAX_TAGS = 15, 20
PENALTY = {"CRITICAL": 15, "HIGH": 8, "MEDIUM": 4, "LOW": 1}
EXTS = {".md", ".txt", ".json", ".html", ".htm"}
SKIP_DIRS = {"node_modules", "__pycache__", "venv", "dist", "build"}
SKIP_NAME = re.compile(r"output|report|readme|changelog|license|skill\.md|listing", re.I)

DILUTED = {"indie", "action", "adventure", "singleplayer", "2d", "3d", "casual", "strategy"}

CATEGORIES = {
    "sub-genre": r"rogue(like|lite)|metroidvania|souls-?like|deckbuild|city builder|"
        r"tower defense|bullet hell|survivors|visual novel|jrpg|crpg|tactical rpg|"
        r"action rpg|dungeon crawler|platformer|survival horror|4x|\brts\b|grand strategy|"
        r"auto battler|farming sim|idle|incremental|"
        r"point & click|puzzle|hack and slash|beat 'em up|shoot 'em up|racing|management",
    "core mechanic": r"turn-based|real-time with pause|grid-based|\bcrafting|base building|stealth|"
        r"permadeath|procedural|deckbuilding|card battler|dice|physics|time manipulation|"
        r"resource management|parry|\bcombat|automation|\bbuilding|"
        r"choices matter|exploration|loot|trading|"
        r"tactical|hacking|fishing|farming|cooking",
    "visual/camera": r"pixel|isometric|top-down|first-person|third person|third-person|"
        r"side scroller|hand-drawn|low-poly|voxel|2\.5d|stylized|anime|minimalist|"
        r"realistic|retro|colorful|noir",
    "theme": r"fantasy|sci-fi|cyberpunk|steampunk|horror|post-apocalyptic|medieval|space|"
        r"western|military|war\b|lovecraftian|zombies|vampire|mythology|historical|"
        r"mystery|cozy|nature|magic|demons|robots|aliens|"
        r"surreal|crime",
}

CLICHES = [
    r"embark on (an?|your) (epic |unforgettable |grand )?(journey|quest|adventure)",
    r"unravel the (mysteries|mystery|secrets)", r"immerse yourself",
    r"(stunning|breathtaking) (visuals|graphics|world)",
    r"(thrilling|epic|unforgettable) (adventure|experience|journey)",
    r"unique (mechanics|gameplay|experience)", r"(rich|deep) (lore|storyline|narrative)",
    r"choose your own path", r"master the art of", r"test your (skills|wits|mettle)",
    r"like never before", r"endless possibilities",
    r"(captivating|gripping|compelling) (story|narrative|tale)", r"seamless(ly)? blends?",
]

VERBS = (
    "ambush automate battle bluff bribe brew build burn capture cast chain chase climb collect "
    "combine command conquer construct control cook craft cut dash deal defend deflect deploy "
    "destroy dig dodge draft draw drive duel escape evade expand explore farm fight fish flank "
    "fly forge gather grapple grow hack harvest heal hide hire hunt infiltrate interrogate jump "
    "launch lead loot lure manage merge mine negotiate outrun outsmart parry place plan plant "
    "protect race raid rebuild recruit repair rescue rewind roll run sacrifice sail salvage "
    "scavenge sell shoot slash slay smash sneak solve spend stack steal steer survive swap swing "
    "tame throw trade trap upgrade wield"
).split()


def _forms(v):
    stem = v[:-1] if v.endswith("e") else v
    out = {v, v + "s", v + "es", stem + "ing"}
    if len(v) <= 5 and v[-1] not in "aeiouwy" and v[-2] in "aeiou":
        out.add(v + v[-1] + "ing")
    return out


VERB_RE = re.compile(r"\b(%s)\b" % "|".join(
    sorted({f for v in VERBS for f in _forms(v)}, key=len, reverse=True)), re.I)
LORE_RE = re.compile(
    r"(centuries|millennia|eons|a thousand years) (ago|after|before)|long ago|in a (world|land|realm)|"
    r"legends? (tells?|says?|speaks?)|once upon|ancient (prophecy|evil|order|kingdom|curse)|"
    r"the (kingdom|realm|empire) of|has fallen|forgotten (age|era|gods)|prophecy", re.I)
STUDIO_RE = re.compile(
    r"\b(our (studio|team)|we are a|we're a|founded in|passion project|love letter|solo dev\w*|"
    r"(two|three|four|small) (friends|person|team)|years (in the making|of development)|"
    r"(made|developed|created|brought to you) by)\b", re.I)
VISUAL_RE = re.compile(r"\[img|\[video|<img|<video|\.gif\b|\.webm\b|\.mp4\b|\[gif\b", re.I)
CTA_RE = re.compile(r"\bwish-?list|\bdemo\b|\bplaytest\b", re.I)
HEAD_RE = re.compile(r"^\s*(?:#{1,6}\s+(.*)|\[h[1-3]\](.*?)(?:\[/h[1-3]\])?\s*$)", re.I)
INLINE_RE = re.compile(r"^\s*[*_]*(short[ _-]description|tags)[*_]*\s*:[*_]*\s*(.+)$", re.I)
LIST_RE = re.compile(r"^\s*([-*+]|\d+[.)]|\[/?(list|olist|\*))", re.I)
BULLET_RE = re.compile(r"^\s*([-*+]|\d+[.)]|\[\*\])\s*")


class Page:
    def __init__(self):
        self.short = []   # (text, citation)
        self.tags = []    # (tag, citation)
        self.body = []    # (file, [(line_no, text)])

    def add_tags(self, raw, cite):
        for t in re.split(r"[,;|]", raw):
            t = t.strip(" \t`*_\"'")
            if t:
                self.tags.append((t, cite))


def parse_lines(page, name, lines):
    mode, short, body = None, [], []
    for no, line in lines:
        inline, head = INLINE_RE.match(line), HEAD_RE.match(line)
        if inline:
            if inline.group(1).lower() == "tags":
                page.add_tags(inline.group(2), "%s:%d" % (name, no))
            else:
                page.short.append((inline.group(2).strip(), "%s:%d" % (name, no)))
            continue
        if head:
            if short:
                page.short.append((" ".join(t for _, t in short), "%s:%d" % (name, short[0][0])))
                short = []
            title = (head.group(1) or head.group(2) or "").lower()
            if re.search(r"short (description|desc|pitch)", title):
                mode = "short"
                continue
            if re.fullmatch(r"\W*(steam |store |user )?tags\b.*", title):
                mode = "tags"
                continue
            mode = None
        if mode == "short":
            if line.strip():
                short.append((no, line.strip()))
            elif short:
                page.short.append((" ".join(t for _, t in short), "%s:%d" % (name, short[0][0])))
                short, mode = [], None
        elif mode == "tags":
            if line.strip():
                page.add_tags(BULLET_RE.sub("", line), "%s:%d" % (name, no))
        else:
            body.append((no, line))
    if short:
        page.short.append((" ".join(t for _, t in short), "%s:%d" % (name, short[0][0])))
    if any(t.strip() for _, t in body):
        page.body.append((name, body))


def parse_json(page, name, raw):
    try:
        data = json.loads(raw)
    except ValueError:
        return False
    cursor = [0]

    def cite(value):
        needle = json.dumps(value, ensure_ascii=False)
        pos = raw.find(needle, cursor[0])
        if pos < 0:
            pos = raw.find(json.dumps(value))
        if pos < 0:
            return "%s:1" % name
        cursor[0] = pos + 1
        return "%s:%d" % (name, raw.count("\n", 0, pos) + 1)

    def take_tags(items):
        for item in items:
            t = item.get("name") if isinstance(item, dict) else item
            if isinstance(t, str) and t.strip():
                page.tags.append((t.strip(), cite(t)))

    def walk(node):
        if isinstance(node, list):
            for x in node:
                if isinstance(x, (dict, list)):
                    walk(x)
        elif isinstance(node, dict):
            for k, v in node.items():
                key = k.lower()
                if key in ("short_description", "short_desc") and isinstance(v, str):
                    page.short.append((v.strip(), cite(v)))
                elif key in ("tags", "steam_tags") and isinstance(v, list):
                    take_tags(v)
                elif key in ("about", "about_the_game", "detailed_description") and isinstance(v, str):
                    no = int(cite(v).rsplit(":", 1)[1])
                    page.body.append((name, [(no, t) for t in v.split("\n")]))
                elif isinstance(v, (dict, list)):
                    walk(v)

    if isinstance(data, list) and data and all(isinstance(x, str) for x in data):
        take_tags(data)
    else:
        walk(data)
    return True


class SteamHTML(HTMLParser):
    VOID = {"img", "br", "hr", "meta", "link", "input", "source", "wbr"}
    MARK = {"h1": "[h1]", "h2": "[h2]", "h3": "[h3]", "ul": "[list]", "ol": "[list]",
            "li": "[*]", "img": "[img]", "video": "[video]"}

    def __init__(self):
        super().__init__()
        self.lines, self.stack, self.short, self.tags = {}, [], [], []

    def _put(self, text):
        no = self.getpos()[0]
        self.lines[no] = self.lines.get(no, "") + text

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        kind = ("short" if "game_description_snippet" in cls else
                "tag" if "app_tag" in cls.split() else
                "skip" if tag in ("script", "style", "title") else None)
        if kind in ("short", "tag"):
            (self.short if kind == "short" else self.tags).append(["", self.getpos()[0]])
        if tag not in self.VOID:
            self.stack.append((tag, kind))
        if tag in self.MARK:
            self._put(self.MARK[tag])

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        kinds = {k for _, k in self.stack}
        if "skip" in kinds:
            return
        if "short" in kinds:
            self.short[-1][0] += data
        elif "tag" in kinds:
            self.tags[-1][0] += data
        else:
            no = self.getpos()[0]
            for i, part in enumerate(data.split("\n")):
                self.lines[no + i] = self.lines.get(no + i, "") + part


def parse_html(page, name, raw):
    p = SteamHTML()
    p.feed(raw)
    p.close()
    for text, no in p.short:
        page.short.append((" ".join(text.split()), "%s:%d" % (name, no)))
    for text, no in p.tags:
        t = " ".join(text.split())
        if t and t != "+":
            page.tags.append((t, "%s:%d" % (name, no)))
    last = max(p.lines) if p.lines else 0
    parse_lines(page, name, [(n, p.lines.get(n, "")) for n in range(1, last + 1)])


def collect(target):
    if target.is_file():
        return target.parent, [target]
    files = []
    for f in sorted(target.rglob("*")):
        parts = f.relative_to(target).parts
        if any(x.startswith(".") or x in SKIP_DIRS for x in parts):
            continue
        if f.is_file() and f.suffix.lower() in EXTS and not SKIP_NAME.search(f.name):
            files.append(f)
    return target, files


def audit(page, fallback):
    findings, cliches = [], []

    def add(area, code, sev, cite, msg):
        findings.append({"area": area, "issue": code, "severity": sev,
                         "citation": cite, "message": msg})

    def scan_cliches(text, cite, sev, area):
        spans = []
        for pat in CLICHES:
            for m in re.finditer(pat, text, re.I):
                if any(m.start() < e and b < m.end() for b, e in spans):
                    continue
                spans.append(m.span())
                cliches.append({"phrase": m.group(0), "severity": sev, "citation": cite})
                add(area, "cliche", sev, cite, 'Generic phrase: "%s". Use a verb, number or player fantasy.'
                     % m.group(0))

    a = "short_description"
    if not page.short:
        add(a, "short_desc_missing", "CRITICAL", fallback, "No short description found.")
    for text, cite in page.short:
        n = len(text)
        if n > LIMIT:
            add(a, "short_desc_over_limit", "CRITICAL", cite,
                "%d characters; Steam's limit is %d. Cut at least %d." % (n, LIMIT, n - LIMIT))
        if not VERB_RE.search(text[:HOOK_WINDOW]):
            add(a, "hook_missing", "HIGH", cite,
                'No recognized gameplay verb in the first %d characters: "%s"' % (HOOK_WINDOW, text[:HOOK_WINDOW]))
        m = LORE_RE.search(text)
        if m:
            add(a, "lore_dump", "HIGH", cite, 'Lore framing in the short pitch: "%s"' % m.group(0))
        m = STUDIO_RE.search(text)
        if m:
            add(a, "studio_backstory", "HIGH", cite, 'Studio backstory in the short pitch: "%s"' % m.group(0))
        scan_cliches(text, cite, "HIGH", "copy")

    seen, tags = set(), []
    for t, cite in page.tags:
        if t.lower() in seen:
            add("tags", "duplicate_tag", "LOW", cite, 'Duplicate tag "%s".' % t)
        else:
            seen.add(t.lower())
            tags.append((t, cite))
    diluted = [{"tag": t, "position": i, "citation": c}
               for i, (t, c) in enumerate(tags[:5], 1) if t.lower() in DILUTED]
    missing = []
    if not tags:
        add("tags", "tags_missing", "CRITICAL", fallback, "No tag list found.")
        spec = 0
    else:
        for d in diluted:
            add("tags", "diluted_top5_tag", "CRITICAL" if len(diluted) >= 3 else "HIGH", d["citation"],
                '"%s" wastes Top-5 slot %d; too broad to match similar games.'
                % (d["tag"], d["position"]))
        pool = [t.lower() for t, _ in tags if t.lower() not in DILUTED]
        missing = [c for c, pat in CATEGORIES.items() if not any(re.search(pat, t) for t in pool)]
        for c in missing:
            add("tags", "missing_tag_category", "MEDIUM", tags[0][1], "No recognized %s tag." % c)
        n = len(tags)
        if n < MIN_TAGS:
            add("tags", "too_few_tags", "HIGH", tags[0][1], "%d tags; target %d-%d." % (n, MIN_TAGS, MAX_TAGS))
        elif n > MAX_TAGS:
            add("tags", "too_many_tags", "MEDIUM", tags[MAX_TAGS][1], "%d tags; keep the best %d." % (n, MAX_TAGS))
        spec = max(0, 100 - 12 * len(diluted) - 10 * len(missing)
                   - min(20, 2 * max(0, MIN_TAGS - n)) - (5 if n > MAX_TAGS else 0))

    f = "formatting"
    for name, lines in page.body:
        block = []
        for no, line in lines + [(0, "")]:
            if line.strip() and not HEAD_RE.match(line) and not LIST_RE.match(line):
                block.append((no, line.strip()))
            else:
                size = sum(len(t) for _, t in block)
                if block and (size > WALL_CHARS or len(block) > WALL_LINES):
                    add(f, "wall_of_text", "MEDIUM", "%s:%d" % (name, block[0][0]),
                        "Paragraph of %d characters over %d source line(s). Split it or convert to bullets."
                        % (size, len(block)))
                block = []
            if line.strip():
                scan_cliches(line, "%s:%d" % (name, no), "MEDIUM", "copy")
    if not page.body:
        add(f, "about_missing", "CRITICAL", fallback, "No About This Game body text found.")
    else:
        text = "\n".join(t for _, ls in page.body for _, t in ls)
        name, lines = page.body[0]
        first = "%s:%d" % (name, next((no for no, t in lines if t.strip() and not HEAD_RE.match(t)), 1))
        heads = len(re.findall(r"\[h[23]\]", text, re.I))
        visuals = len(VISUAL_RE.findall(text))
        if not re.search(r"\[h2\]", text, re.I):
            add(f, "missing_h2", "HIGH", first, "No [h2] section headings.")
        if not re.search(r"\[list\]", text, re.I) or "[*]" not in text:
            add(f, "missing_list", "HIGH", first, "No [list] / [*] feature bullets.")
        if not visuals:
            add(f, "missing_visual_cues", "HIGH", first, "No GIF, image or video cues.")
        elif visuals < heads - 1:
            add(f, "sparse_visual_cues", "LOW", first, "%d visual(s) for %d headed sections." % (visuals, heads))
        if not CTA_RE.search(text):
            add(f, "missing_cta", "HIGH", first, "No Wishlist or Demo call to action.")

    pillars = {"short_description": 25, "tags": round(spec / 4), "copy": 25, "formatting": 25}
    for x in findings:
        if x["area"] != "tags":
            pillars[x["area"]] = max(0, pillars[x["area"]] - PENALTY[x["severity"]])
    order = list(PENALTY)
    findings.sort(key=lambda x: order.index(x["severity"]))
    first_short = page.short[0] if page.short else (None, None)
    return {
        "wishlist_readiness_score": sum(pillars.values()),
        "score_breakdown": pillars,
        "tag_specificity_score": spec,
        "short_desc_char_count": len(first_short[0]) if page.short else None,
        "short_desc_citation": first_short[1],
        "tag_count": len(tags),
        "tags": [t for t, _ in tags],
        "top5_diluted_tags": diluted,
        "missing_tag_categories": missing,
        "cliche_hits": cliches,
        "bbcode_issues": [x for x in findings if x["area"] == "formatting"],
        "severity_counts": {s: sum(x["severity"] == s for x in findings) for s in order},
        "findings": findings,
    }


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--text", help="check one short-description candidate instead of a path")
    args = ap.parse_args()
    if args.text is not None:
        t = args.text.strip()
        out = {"short_desc_char_count": len(t), "within_limit": 0 < len(t) <= LIMIT,
               "gameplay_verb_in_first_120": bool(VERB_RE.search(t[:HOOK_WINDOW])),
               "lore_framing": bool(LORE_RE.search(t)), "studio_backstory": bool(STUDIO_RE.search(t)),
               "cliche_hits": [m.group(0) for p in CLICHES for m in re.finditer(p, t, re.I)]}
    else:
        target = Path(args.path)
        if not target.exists():
            sys.exit("error: path not found: %s" % args.path)
        root, files = collect(target)
        page, scanned, skipped = Page(), [], []
        for fp in files:
            name = fp.relative_to(root).as_posix()
            try:
                raw = fp.read_text(encoding="utf-8-sig", errors="replace")
            except OSError as e:
                skipped.append({"file": name, "reason": str(e)})
                continue
            ext = fp.suffix.lower()
            if ext == ".json":
                if not parse_json(page, name, raw):
                    skipped.append({"file": name, "reason": "invalid JSON"})
                    continue
            elif ext in (".html", ".htm"):
                parse_html(page, name, raw)
            else:
                parse_lines(page, name, list(enumerate(raw.splitlines(), 1)))
            scanned.append(name)
        if not scanned:
            sys.exit("error: no readable draft in %s" % args.path)
        out = {"target": args.path, "files_scanned": scanned, "files_skipped": skipped}
        out.update(audit(page, scanned[0] + ":1"))
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
