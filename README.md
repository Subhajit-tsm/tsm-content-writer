# TSM Content Writer

A Claude skill (packaged as a plugin) that writes publish-ready, SEO-optimised content in Thinksurf Media's house style from a one-line topic dump.

## What it does
1. Reads your dump and fills the TSM brief (focus + secondary keywords, location, word target).
2. Researches on its own: the client's website (facts, proof points, contact details), the live Google results for the keyword (what competitors cover, what they miss, People Also Ask), and authoritative sources for every fact.
3. Writes in the voice learned from 170+ published TSM pieces (UTW, Sitaram Spinners, VeroSmart, AEONA, Bharat Caravans, Elysian, STFX, Veeom, Holm Energy, Creative Automation).
4. Removes AI tells and runs a scripted QA gate (keyword placement, meta lengths, rhythm, banned phrases, British spelling, every figure traced to a source).
5. Hands over the finished doc with meta title, meta description, a fact log and anything you must confirm with the client.

It can also rewrite or humanise a draft you paste in, keeping the facts and keywords and rebuilding the voice.

## Formats
Web blog (default) · Web page (service / treatment / product / home rewrite) · Collection page · LinkedIn article · Press release · PR feature article.

## Install
Copy `skills/tsm-content-writer/` into `~/.claude/skills/`, or add this repo as a plugin (manifest: `.claude-plugin/plugin.json`).

## How to use
Just type the topic the way you would in the content sheet. Examples:
- `UTW blog: plywood shuttering sizes for residential projects`
- `aeona.in blog - liposuction vs tummy tuck, focus kw tummy tuck surgery, gurugram`
- `LinkedIn article for Creative Automation: why UAE plants should stock spare sensors locally. kw: industrial sensor supplier UAE`
- `Press release: VeroSmart launches linen collection, July 2026, details below...`
- `Rewrite this blog for Sitaram Spinners and make it sound human: <paste draft>`

Give the client's website if it is not obvious. Add anything you already know (keywords, word count, offers, facts from the client) and it will use it.

## Layout
```
.claude-plugin/plugin.json
skills/tsm-content-writer/
  SKILL.md                    workflow, rewrite mode, hand-over rules
  assets/output-template.md   brief block, content, hand-over note, fact log
  scripts/qa_check.py         QA gate (PASS / WARN / FAIL, exit 1 on FAIL)
  references/
    research.md               client site, SERP scan, fact log rules
    formats.md                blueprints per content type
    voice.md                  house voice and hook archetypes
    seo.md                    keyword, meta, heading and link rules
    ai-tells.md               AI phrasing to remove
    examples/                 five sample pieces (B2B, D2C, medical, LinkedIn, press)
```

## QA gate
```bash
python skills/tsm-content-writer/scripts/qa_check.py draft.md
python skills/tsm-content-writer/scripts/qa_check.py draft.md --type linkedin --kw "industrial sensor supplier UAE"
```
The script reads the brief block at the top of the draft; flags override it. Only the text between the H1 and `<!-- end-of-content -->` is checked. Fix every FAIL before handing over. Do not run it on `references/examples/`: it checks for lines copied from those files, so they fail by design.

## Requirements
- **Web search must be on** (claude.ai: enable web search; Claude Code/Cowork: works by default). Without it the skill writes only from what you give it and flags every claim.
- **Code execution and Python 3** for the QA script (on by default in Cowork and Claude Code).

## Things to know
- It never invents numbers, clients, awards or testimonials. Anything it could not verify appears as `[CONFIRM: ...]` and in the hand-over note. Clear those before publishing.
- No tool can guarantee a pass on AI detectors. This skill controls what detectors and editors react to: generic phrasing, flat rhythm, stock transitions and thin information.
- MCBs, ad hooks, WhatsApp sequences and video scripts are handled by the go-science skill, not this one.
- Word targets: blog 1,000-1,200. The sister skill `write-like-paulomi` caps blogs at 1,000, so follow the skill you invoked.

## Changelog
- **1.1.0**
  - Added a rewrite/humanise mode to `SKILL.md`, which the skill description already promised.
  - Documented the `qa_check.py` flags and the example-file caveat.
  - Added a pointer to the sister skill `write-like-paulomi`.
  - README now covers install, layout, the QA gate and this changelog.
- **1.0.0** First release.

Prepared by Sam.
