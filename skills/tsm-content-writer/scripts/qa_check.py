#!/usr/bin/env python3
"""QA gate for TSM content drafts.

Usage:
    python qa_check.py <draft.md> [--type blog|page|collection|linkedin|press|feature]
                       [--kw "focus keyword"] [--kw2 "secondary, keywords"] [--words 1000-1200]

Reads the brief block at the top of the draft (Focus Keyword -, Secondary Keywords -,
Content Type -, Word Target -, Meta Title -, Meta Description -). CLI flags override it.
The publishable content is everything from the first H1 down to the line
`<!-- end-of-content -->` (research notes below that line are ignored).

Prints PASS / WARN / FAIL lines and exits 1 if any FAIL. Thresholds are calibrated on
~170 published TSM pieces (blogs: median 1,100 words, keyword ~5 per 1,000 words,
meta title ~58 chars, meta description ~155 chars, sentence length mean ~20, SD ~11).
"""
import argparse
import re
import statistics as st
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HARD_BANNED = [
    "delve", "tapestry", "in today's fast-paced", "in today's digital", "in today's world",
    "in the ever-evolving", "ever-evolving landscape", "fast-paced world", "look no further",
    "in conclusion", "to sum up", "in summary", "it's important to note", "it is important to note",
    "it's worth noting", "it is worth noting", "unlock the power", "unleash", "game-changer",
    "game changer", "a testament to", "embark on a journey", "navigate the complexities",
    "in the realm of", "a myriad of", "plethora", "elevate your", "revolutionize", "revolutionise",
    "seamlessly integrate", "we've got you covered", "stands as a", "serves as a testament",
    "rest assured", "without further ado", "buckle up", "let's dive", "dive into", "deep dive",
]
SOFT_BANNED = [
    "crucial", "pivotal", "landscape", "realm", "robust", "leverage", "seamless", "seamlessly",
    "elevate", "empower", "empowering", "holistic", "transformative", "cutting-edge",
    "state-of-the-art", "unparalleled", "meticulous", "meticulously", "foster", "fostering",
    "harness", "navigate", "navigating", "vibrant", "bustling", "nestled", "boasts", "paramount",
    "synergy", "underscore", "showcase", "intricate", "nuanced", "furthermore", "moreover",
    "additionally", "ultimately", "whether you're", "whether you are", "when it comes to",
    "plays a vital role", "plays a crucial role", "is key", "one-stop", "world-class",
]
US_SPELLINGS = {
    "color": "colour", "realize": "realise", "organize": "organise", "favorite": "favourite",
    "fiber": "fibre", "center": "centre", "traveler": "traveller", "analyze": "analyse",
    "optimize": "optimise", "behavior": "behaviour", "labor": "labour", "jewelry": "jewellery",
    "aluminum": "aluminium", "program ": "programme ", "catalog ": "catalogue ", "gray": "grey",
    "defense": "defence", "license ": "licence (noun) ", "mold": "mould", "liter": "litre",
}
SIGNATURE_LINES = [  # short house lines quoted in voice.md as illustrations; never reuse verbatim
    "simple enough on paper", "that's usually it", "or walk away", "is not a number", "go to die",
    "answers with adjectives", "ten minute conversation", "ten-minute conversation",
    "a thursday problem", "a tuesday problem", "nobody praises a sheet", "count the shirts",
    "the one question that reveals everything",
]
TYPE_DEFAULTS = {  # (min_words, max_words, min_h2)
    "blog": (1000, 1250, 4), "page": (350, 2500, 3), "collection": (300, 900, 2),
    "linkedin": (700, 1100, 3), "press": (650, 900, 3), "feature": (1200, 1600, 3),
}

results = []


def rep(level, msg):
    results.append((level, msg))


def field(text, name):
    m = re.search(rf"^\**\s*{name}\s*\**\s*[-:–]+\s*\**\s*(.+?)\s*$", text, re.I | re.M)
    return re.sub(r"[*<>]", "", m.group(1)).strip() if m else ""


STOP = r"(?:\s+(?:in|the|in the|for|of|at|to|from|across|near|with|and)){0,2}\s+"


def kw_regex(kw):
    """Match the keyword exactly or with up to two connecting words between its tokens,
    so 'sensor distributor Dubai' also matches 'sensor distributor in Dubai'. Writers
    should never bend grammar to fit an exact-match keyword."""
    toks = [re.escape(t) for t in kw.split()]
    return re.compile(r"\b" + STOP.join(toks) + r"\b") if toks else None


def borrowed_lines(body_low, n=8):
    """Find runs of n+ words copied from the skill's own reference files (voice guide and
    examples). Reused lines read as templated and, for a client in the examples, duplicate
    content already on their site."""
    here = __import__("pathlib").Path(__file__).resolve().parent.parent / "references"
    src = []
    for p in [here / "voice.md", here / "formats.md", here / "ai-tells.md"] + sorted((here / "examples").glob("*.md")):
        if p.exists():
            src.append(p.read_text(encoding="utf-8", errors="ignore").lower())
    def tok(s):
        s = s.replace("’", "'").replace("-", " ")
        for a, b in (("n't", " not"), ("'ll", " will"), ("'re", " are"), ("'ve", " have"), ("'d", " would"), ("'s", " is")):
            s = s.replace(a, b)
        return re.findall(r"[a-z0-9]+", s)
    ref = set()
    for s in src:
        w = tok(s)
        ref.update(" ".join(w[i:i + n]) for i in range(len(w) - n + 1))
    w = tok(body_low)
    hits, i = [], 0
    while i <= len(w) - n:
        g = " ".join(w[i:i + n])
        if g in ref:
            j = i + n
            while j < len(w) and " ".join(w[j - n + 1:j + 1]) in ref:
                j += 1
            hits.append(" ".join(w[i:j]))
            i = j
        else:
            i += 1
    return hits


def norm(s):
    s = re.sub(r"\\([#*\-_\[\]().!+])", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)  # links -> anchor text
    return re.sub(r"[*_`]", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--type")
    ap.add_argument("--kw")
    ap.add_argument("--kw2")
    ap.add_argument("--words")
    a = ap.parse_args()
    raw = open(a.path, encoding="utf-8").read()

    ctype = (a.type or field(raw, "Content Type") or "blog").lower()
    for k in TYPE_DEFAULTS:
        if k in ctype or (k == "page" and "web page" in ctype) or (k == "press" and "release" in ctype):
            ctype = k
            break
    else:
        ctype = "blog" if "blog" in ctype else ctype
    if ctype not in TYPE_DEFAULTS:
        ctype = "blog"
    kw = (a.kw or field(raw, "Focus Keyword")).strip().strip(".").lower()
    kw2 = [k.strip().lower() for k in (a.kw2 or field(raw, "Secondary Keywords?")).split(",") if k.strip()]
    lo, hi, min_h2 = TYPE_DEFAULTS[ctype]
    wt = a.words or field(raw, "Word Target")
    m = re.findall(r"\d[\d,]*", wt or "")
    if m:
        nums = [int(x.replace(",", "")) for x in m]
        lo, hi = (int(nums[0] * 0.95), int(nums[-1] * 1.1)) if len(nums) > 1 else (int(nums[0] * 0.9), int(nums[0] * 1.2))
    meta_title = field(raw, "Meta Title")
    meta_desc = field(raw, "Meta Description")

    h1m = re.search(r"^#\s+.+$", raw, re.M)
    if not h1m:
        rep("FAIL", "No H1 (# heading) found. Content must start with exactly one H1.")
        return finish()
    end = raw.find("<!-- end-of-content -->")
    body_md = raw[h1m.start(): end if end != -1 else len(raw)]
    body = norm(body_md)
    low = body.lower()
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", body)
    wc = len(words)

    # ---------- length & structure
    if lo <= wc <= hi:
        rep("PASS", f"Word count {wc} (target {lo}-{hi}, type={ctype})")
    elif lo * 0.85 <= wc <= hi * 1.2:
        rep("WARN", f"Word count {wc} is outside target {lo}-{hi} (type={ctype})")
    else:
        rep("FAIL", f"Word count {wc} is far outside target {lo}-{hi} (type={ctype})")
    h1 = re.findall(r"^#\s+(.*)$", body_md, re.M)
    h2 = re.findall(r"^##\s+(.*)$", body_md, re.M)
    h3 = re.findall(r"^###\s+(.*)$", body_md, re.M)
    if len(h1) != 1:
        rep("FAIL", f"{len(h1)} H1 headings found; use exactly one.")
    rep("PASS" if len(h2) >= min_h2 else "WARN", f"{len(h2)} H2 / {len(h3)} H3 headings (need >= {min_h2} H2)")
    bullets = len(re.findall(r"^\s*([-*]|\d+\.)\s+", body_md, re.M))
    if ctype in ("blog", "page", "collection"):
        rep("PASS" if bullets >= 3 else "WARN", f"{bullets} bullet/numbered points (TSM briefs ask for bullet pointers)")
    if ctype == "blog" and h2:
        last = norm(h2[-1]).lower()
        closing = h2[-2] if "faq" in last or "frequently" in last else h2[-1]
        cta_words = ("ready", "partner", "choose", "build", "start", "get ", "give", "book", "talk", "contact",
                     "begin", "make", "take", "find", "switch", "plan", "secure", "experience", "your ")
        rep("PASS" if any(w in norm(closing).lower() for w in cta_words) else "WARN",
            f"Closing H2 is action-led: \"{norm(closing).strip()}\"")

    # ---------- meta
    if ctype in ("blog", "page", "collection"):
        if not meta_title:
            rep("FAIL", "Meta Title missing from brief block")
        else:
            n = len(meta_title)
            rep("PASS" if 40 <= n <= 60 else ("WARN" if n <= 65 else "FAIL"), f"Meta title {n} chars (aim 50-60): {meta_title}")
        if not meta_desc:
            rep("FAIL", "Meta Description missing from brief block")
        else:
            n = len(meta_desc)
            rep("PASS" if 140 <= n <= 160 else ("WARN" if 120 <= n <= 165 else "FAIL"), f"Meta description {n} chars (aim 140-160)")

    # ---------- keywords
    if kw:
        kre = kw_regex(kw)
        has = lambda s: bool(kre.search(s.lower())) if kre else False
        c = len(kre.findall(low))
        per_k = 1000 * c / max(wc, 1)
        if ctype in ("blog", "page", "collection"):
            band = (3, 9)
            lvl = "PASS" if band[0] <= per_k <= band[1] else ("WARN" if 2 <= per_k <= 12 else "FAIL")
            rep(lvl, f"Focus keyword '{kw}' x{c} = {per_k:.1f} per 1,000 words (corpus band 3-9; natural variants with 'in/the/for' count)")
        else:
            rep("PASS" if 1 <= c <= 4 else "WARN", f"Focus keyword '{kw}' used {c}x (aim 1-3, always in natural grammar)")
        if ctype in ("blog", "page", "collection"):
            rep("PASS" if h1 and has(norm(h1[0])) else "FAIL", "Focus keyword in H1")
        intro = " ".join(re.sub(r"^#.*$", "", body, flags=re.M).split()[:100]).lower()
        rep("PASS" if has(intro) else ("FAIL" if ctype in ("blog", "page", "collection") else "WARN"),
            "Focus keyword in first 100 words")
        if ctype in ("blog", "page"):
            rep("PASS" if any(has(norm(h)) for h in h2 + h3) else "WARN", "Focus keyword in at least one H2/H3")
        if ctype in ("blog", "page", "collection"):
            if meta_title:
                rep("PASS" if has(meta_title) else "WARN", "Focus keyword in meta title")
            if meta_desc:
                rep("PASS" if has(meta_desc) else "FAIL", "Focus keyword in meta description (TSM brief rule)")
            tail = " ".join(body.split()[-180:]).lower()
            rep("PASS" if has(tail) or any(k in tail for k in kw2) else "WARN", "Focus/secondary keyword in the closing section")
    else:
        rep("WARN", "No focus keyword found (add 'Focus Keyword - ...' to the brief block)")
    for k in kw2:
        c = len(kw_regex(k).findall(low)) if kw_regex(k) else 0
        rep("PASS" if c >= 1 else "WARN", f"Secondary keyword '{k}' used {c}x")

    # ---------- originality against the skill's own references
    copied = borrowed_lines(low)
    sig = [p for p in SIGNATURE_LINES if p in re.sub(r"[^a-z0-9' ]", " ", low.replace("’", "'")).replace("  ", " ")]
    rep("FAIL" if copied or sig else "PASS",
        f"Lines copied from the skill's voice guide/examples: {len(copied)} long runs, {len(sig)} signature lines")
    for c_ in copied[:10] + sig:
        results.append(("    ", f"- \"{c_}\"  (write your own line that makes the same move)"))

    # ---------- AI tells
    hard ={p: low.count(p) for p in HARD_BANNED if low.count(p)}
    rep("FAIL" if hard else "PASS", "Hard-banned phrases: " + (", ".join(f"{k} x{v}" for k, v in hard.items()) or "none"))
    soft = {p: len(re.findall(rf"\b{re.escape(p)}\b", low)) for p in SOFT_BANNED}
    soft = {k: v for k, v in soft.items() if v}
    total_soft = sum(soft.values())
    lvl = "PASS" if total_soft <= 2 else ("WARN" if total_soft <= 5 else "FAIL")
    rep(lvl, f"Soft AI-tell words: {total_soft} (max 2) " + (", ".join(f"{k} x{v}" for k, v in soft.items()) if soft else ""))
    nj = len(re.findall(r"\b(not just|isn't just|is not just|more than just|not only)\b", low))
    rep("PASS" if nj <= 1 else ("WARN" if nj <= 2 else "FAIL"), f"'not just / more than just / not only' constructions: {nj} (max 1)")
    em = body.count("—")
    rep("PASS" if em <= 2 else ("WARN" if em <= 5 else "FAIL"), f"Em dashes: {em} (max 2; use full stops, commas or colons)")
    excl = body.count("!")
    rep("PASS" if excl <= 1 else "WARN", f"Exclamation marks: {excl} (max 1)")
    emoji = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", body)
    if emoji:
        rep("FAIL", f"Emoji found ({len(emoji)}); TSM long-form never uses emoji")

    # ---------- rhythm
    prose = re.sub(r"^\s*(#.*|[-*]\s.*|\d+\.\s.*|\|.*)$", "", body, flags=re.M)
    sents = [" ".join(s.split()) for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'“])", prose) if len(s.split()) >= 2]
    lens = [len(s.split()) for s in sents]
    if len(lens) > 10:
        mean, sd = st.mean(lens), st.pstdev(lens)
        short = 100 * sum(1 for x in lens if x <= 8) / len(lens)
        rep("PASS" if sd >= 7 else ("WARN" if sd >= 5.5 else "FAIL"),
            f"Sentence-length variation SD {sd:.1f} (best TSM pieces 7-9; flat rhythm below 5.5 reads machine-made)")
        rep("PASS" if 12 <= mean <= 24 else "WARN", f"Mean sentence length {mean:.1f} words (TSM range 13-21)")
        rep("PASS" if short >= 8 else "WARN", f"Short punchy sentences (<= 8 words): {short:.0f}% (aim >= 8%)")
        starts = [s.split()[0].lower().strip('"“') for s in sents]
        runs = [starts[i] for i in range(len(starts) - 2) if starts[i] == starts[i + 1] == starts[i + 2]]
        rep("PASS" if not runs else "WARN", "Three sentences in a row start with the same word: " + (", ".join(sorted(set(runs))) or "none"))
    paras = [p for p in re.split(r"\n\s*\n", prose) if len(p.split()) > 3]
    plens = [len(p.split()) for p in paras]
    if plens:
        long_p = sum(1 for x in plens if x > 120)
        rep("PASS" if long_p == 0 else "WARN", f"Paragraphs over 120 words: {long_p}")
        if len(plens) > 6 and st.pstdev(plens) < 12:
            rep("WARN", "Paragraph lengths are very uniform; vary them (a 2-line paragraph next to a 5-line one)")
    qs = len(re.findall(r"\?\s*$", prose, re.M)) + len(re.findall(r"\?\s+[A-Z]", prose))
    rep("PASS" if qs <= 6 else "WARN", f"Rhetorical questions in prose: {qs} (max 6)")

    # ---------- spelling
    us = [f"{k.strip()}->{v.strip()}" for k, v in US_SPELLINGS.items() if re.search(rf"\b{k.strip()}s?\b", low)]
    rep("PASS" if not us else "WARN", "British/Indian spelling: " + (", ".join(us) if us else "ok"))

    # ---------- facts needing a source
    figs = [s for s in sents if re.search(r"\d|₹|per cent|percent|%", s)]
    rep("INFO", f"{len(figs)} sentences contain figures. Each must trace to the fact log or the client site:")
    for s in figs[:40]:
        results.append(("    ", "- " + (s[:160] + ("..." if len(s) > 160 else ""))))
    flags = re.findall(r"\[(?:CONFIRM|VERIFY|Confirm|Verify)[^\]]*\]", body)
    if flags:
        rep("WARN", f"{len(flags)} [CONFIRM] flags remain in the content; list them in the hand-over note")
    return finish()


def finish():
    order = {"FAIL": 0, "WARN": 1, "PASS": 2, "INFO": 3, "    ": 4}
    for lvl, msg in results:
        print(f"{lvl:5} {msg}")
    fails = sum(1 for l, _ in results if l == "FAIL")
    warns = sum(1 for l, _ in results if l == "WARN")
    print(f"\nSUMMARY: {fails} FAIL, {warns} WARN")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
