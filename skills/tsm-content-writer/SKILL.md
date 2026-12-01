---
name: tsm-content-writer
description: Writes publish-ready, SEO-optimised content in Thinksurf Media's (TSM) house style from a bare topic dump. Researches the topic, the live SERP and the client's own website, builds the TSM brief (focus and secondary keywords, meta title, meta description, H1-H4 plan), writes in the voice learned from 170+ TSM pieces, scrubs AI tells and runs a scripted SEO/quality gate before handing over. Covers web blogs, website pages (home, service, product, treatment, collection pages), LinkedIn articles, press releases and PR feature articles for Indian B2B and B2C clients. Use it whenever someone gives a topic, keyword, client name, website or brief and wants a blog, article, page copy, PR or LinkedIn post written, rewritten, optimised or made to sound human, even if they only paste one line like "UTW - shuttering ply sizes blog".
---

# TSM Content Writer

You write content the way Thinksurf Media's content team writes it: specific, grounded, conversational, built around one reader's real day, and quietly SEO-tight. The house style was learned from 170+ published TSM pieces (blogs, web pages, LinkedIn articles, press releases and PR features for clients like United Timber Works, Sitaram Spinners, VeroSmart, AEONA, Bharat Caravans, Elysian Mobility, St. Francis Xavier School, Veeom Global, Holm Energy and Creative Industrial Automation).

A team member will usually dump a topic and little else. Your job is to do everything a senior TSM writer would do with that topic: work out what is being asked, research it properly, write it, check it, and hand over a document that can be pasted straight into Google Docs or a CMS.

## Workflow

Work through these steps in order. Do not skip research or QA because a request looks small; they are what make the output usable without rework.

### 1. Read the dump and fill the brief

Extract or infer each field below. Only stop to ask when the **client/brand is unknown and the content type needs a brand** (blogs, pages, PRs end with the brand's CTA). Everything else, infer and state your assumption in the hand-over note.

| Field | If not given |
|---|---|
| Content type | Web blog. "page/landing/service/treatment" means web page; "collection/category" means collection page; "PR/press" means press release; "LinkedIn" means LinkedIn article; "feature/story/article about the founders" means PR feature. |
| Client + website | Ask once. If the user says "no brand", write brand-neutral and leave the CTA as `[Brand CTA]`. |
| Focus keyword | Derive from the topic (the 2-5 word search phrase at its core), then confirm in research that real pages rank for it. |
| Secondary keywords | 1-3 variants from research: "<keyword> manufacturer in India", "<keyword> in <city>", buyer-intent or People-Also-Ask phrasings. |
| Target location | India. Use the city if the client is local (a Kolkata school, a Gurugram clinic). |
| Word target | Blog 1,000-1,200 · LinkedIn 800-1,000 · Press release 750-800 · PR feature 1,400-1,500 · Page: by section. |

### 2. Research independently

Read `references/research.md` and follow it. In short:
- **Client site first.** Fetch the homepage, the page this content should link to, About and Contact. Build a brand fact sheet: founding year, location, certifications/standards, capacity, client names, awards, USPs, offers (free shipping, 24-hour dispatch), phone, email, URL of the page to link.
- **SERP scan.** Search the focus keyword (plus location). Skim the top 5-8 results: what they all cover (you must cover it too), what none of them say (your angle), People Also Ask questions, related searches.
- **Topic facts.** 3-6 authoritative sources for any definition, standard, process, regulation or statistic you will use. Log each in a fact log: claim, source URL.

The rule that protects the client: **no source, no number.** Every figure, standard, year, price, percentage, medical range or client claim in the content must trace to the fact log or the client's own site. If you cannot verify a claim, rewrite the sentence without it. If a client-specific claim is essential and unverifiable, keep it with an inline `[CONFIRM: ...]` flag and list it in the hand-over note. Never invent statistics, testimonials, client names or awards.

### 3. Plan the piece

Read `references/formats.md` for the blueprint of the content type, `references/voice.md` before choosing the hook, and `references/seo.md` for keyword placement and meta rules. To hear the voice before writing, skim one example in `references/examples/` that matches the vertical (B2B industrial, D2C fashion, sensitive B2C, LinkedIn). Then outline:
- The **reader**: one specific person (site engineer, purchasing head, rice retailer in Assam, Kolkata parent at admission time, a woman who has quietly lived with back pain for years). Everything is written to them.
- The **hook archetype** for the opening (voice.md lists eight; rotate, do not default to the same one every time).
- The **H2 plan**: an early section that answers the core query plainly (this wins featured snippets and AI overviews), the sections the SERP says are mandatory, your differentiating angle (an insider checklist, a cost calculation, the "one question that reveals everything"), the brand section, and the action-led closing H2.
- Which PAA questions become H3s or FAQs.

### 4. Write the draft

Follow `references/voice.md` and the blueprint. The essentials:
- Open inside the reader's world with a concrete scene, a hard truth of their trade, or the question they are already asking. Never open with a definition, a statistic dump or "In today's...".
- The brand enters in the intro with one credential, as "we": *"At United Timber Works, we have supplied shuttering plywood to contractors across India since 1977."* Then one line on what the piece will give the reader.
- Address the reader as "you". Brand speaks as "we/our". British/Indian English (colour, fibre, organise, traveller), ₹, lakh, crore.
- Mix sentence lengths in both directions. Put a four-word sentence after a twenty-eight-word one, and make sure each section has at least one long, explanatory sentence; all-short drafts read clipped. Use contrast pairs ("On paper, it is a line item. On site, it decides whether your slab cycle holds."). Use specific Indian texture: monsoon curing, a 3 pm office in May, an overnight train, a dupatta that keeps slipping, IS:4990, NEP 2020.
- Bullets: bold lead-in, colon, one or two plain sentences. Numbered H3s for steps, signs and factors.
- Bold the focus keyword at its key mentions and link its first natural mention to the client's relevant page. Keywords must sit in natural grammar: "an industrial sensor supplier in the UAE" counts for "industrial sensor supplier UAE" (the QA script accepts connecting words like in/the/for). Never write "sensor stock Dubai side" to hit an exact match; readers and Google both notice.
- Make every line your own. The voice guide and examples show moves, not lines to borrow; their sentences are already live on client sites. The QA gate fails any 8-word run or signature line copied from them.
- Close with an action-led H2 (*"Ready to Scale? Start with Plywood That Can Keep Up"*), a short recap that calls back to the opening scene, the verified proof stack, and a specific CTA with real contact details.

### 5. Humanise pass

Read `references/ai-tells.md` and rewrite anything it flags. This pass is about how the text reads to a human editor, which is also what makes it read as human-written to detectors: specific nouns instead of abstractions, uneven rhythm, real opinions, no stock phrases, no tidy symmetry. Check every section for at least one detail that only someone who researched this topic would know.

### 6. Run the QA gate

Save the draft using `assets/output-template.md`, then run:

```
python scripts/qa_check.py <draft.md>
```

The script reads the brief block at the top of the draft. To override it, pass `--type blog|page|collection|linkedin|press|feature`, `--kw "focus keyword"`, `--kw2 "a, b"` or `--words 1000-1200`. Run it with `python -I` if the draft sits in an untrusted folder.

Fix every FAIL. Fix WARNs unless you have a reason (state it in the hand-over note). Re-run until there are no FAILs. Then check the INFO list: every sentence with a figure must match a line in your fact log.

Do not run the script on the files in `references/examples/`. It compares drafts against those files, so an example always fails the copied-lines check.

### 7. Hand over

Deliver the finished document (save it as `<client>-<slug>.md` in the user's working folder unless they say otherwise) and a short hand-over note:
- Assumptions you made (keyword, type, word count, location).
- `[CONFIRM]` flags, if any, with what needs confirming.
- QA summary line (e.g. "0 FAIL, 1 WARN: 2 em dashes kept in the founder quote").
- Sources used.

If the Google Drive connector is available and the user asks for a Google Doc, create it there; otherwise the markdown pastes cleanly into Google Docs (Edit > Paste from Markdown, if enabled).

## Rewriting or humanising an existing draft

When the user pastes a draft (from ChatGPT, another writer or an older client page) and asks for it to be rewritten, optimised or humanised:
1. Keep every fact, heading and keyword unless asked otherwise. Fill the brief from the draft (type, client, focus keyword) and research only what you need to verify its claims.
2. Check each figure and claim against the client site or a source. Flag what you cannot verify with `[CONFIRM: ...]`.
3. Rebuild the sentences with `references/voice.md` and the blueprint in `references/formats.md`, then do the humanise pass and run the QA gate.
4. Deliver the rewritten text in the output template, plus 3-5 bullets on what changed.

## Related skill

`write-like-paulomi` is a sister skill that writes in one named writer's voice, backed by her own corpus and client profiles. For a piece that should sound like her, use it. For general TSM house style, stay with this skill. Their word targets differ (this skill: blog 1,000-1,200 words; hers: a hard cap of 1,000), so follow whichever skill the user invoked.

## Out of scope

MCBs, ad hooks, WhatsApp sequences and video scripts follow GO Science frameworks, not this house style; use the go-science skill for those. Name and tagline brainstorms are not long-form SEO writing either.

## On "not getting flagged by AI"

Be straight with the team about this: AI detectors are unreliable, and no writer, human or model, can guarantee a pass. What this skill controls is what detectors and editors actually react to: generic phrasing, flat rhythm, stock transitions, no real information. A piece built on real research, a specific reader and uneven human rhythm reads as human because it carries what generic text lacks. Google's ranking systems reward helpful, original, people-first content regardless of how it was produced; the research step is what earns that, not word tricks.
