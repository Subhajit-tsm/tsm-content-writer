# AI Tells: What to Remove and What to Do Instead

Run this pass after the draft is complete. The QA script catches the word-level tells; the structural ones need your judgement.

## Word and phrase level

**Never use** (QA fails on these): delve, tapestry, in today's fast-paced / digital world, ever-evolving landscape, look no further, in conclusion, to sum up, in summary, it's important to note, it's worth noting, unlock the power, unleash, game-changer, a testament to, embark on a journey, navigate the complexities, in the realm of, a myriad of, plethora, elevate your, revolutionise, seamlessly integrate, we've got you covered, rest assured, without further ado, buckle up, let's dive in, deep dive.

**Use at most twice in total** (QA warns): crucial, pivotal, landscape, realm, robust, leverage, seamless, elevate, empower, holistic, transformative, cutting-edge, state-of-the-art, unparalleled, meticulous, foster, harness, navigate, vibrant, bustling, nestled, boasts, paramount, synergy, underscore, showcase, intricate, nuanced, furthermore, moreover, additionally, ultimately, "whether you're", "when it comes to", "plays a vital role", world-class, one-stop.

**Swap the abstraction for the thing.**

| Instead of | Write |
|---|---|
| ensures optimal performance | holds its shape after 40 washes / survives 25 pours |
| a wide range of solutions | ankle, crew and calf lengths in five colours |
| enhances customer satisfaction | the shopkeeper's regulars come back for the same bag |
| state-of-the-art facility | AFIS and HVI testing in our own lab (if verified) |
| plays a crucial role in | decides / sets / is why |
| it is essential to consider | check |

## Structural tells

These read as machine-made even when every word is fine.

- **"Not X, but Y" / "It's not just X, it's Y."** Once per piece, maximum. Usually the second half alone is the stronger sentence.
- **Rule of three everywhere.** Three adjectives, three benefits, three bullets in every list. Vary: two, four, one.
- **Mirror-image sections.** Every H3 the same length and shape (claim, explanation, benefit). Let one section be two lines and another be a short list.
- **Uniform paragraphs.** Five paragraphs of four sentences each. Break the pattern on purpose.
- **Flat rhythm.** Every sentence 15-20 words. Follow a long sentence with a very short one. The QA script measures this.
- **Signposting.** "Let's explore...", "In this section we will...", "Here's everything you need to know". Just say the thing.
- **Hedging stacks.** "may potentially help to somewhat improve". Pick one hedge, only where it is medically or factually needed.
- **Rhetorical question chains.** Three questions in a row in an intro. One is plenty.
- **Synonym cycling.** Calling the same product "the panel", "the sheet", "the board", "the solution" to avoid repetition. Real writers repeat the right word.
- **Colon headings everywhere.** "Durability: The Key Factor". Use colons in the H1 if needed, rarely in H2s.
- **Summary conclusions.** A last section that restates every H2. Close with a callback, a decision and a CTA instead.
- **Empty superlatives about the brand.** "We are committed to excellence and quality." Replace with one proof: a year, a standard, a number, a client, a promise.
- **Em-dash chains** and exclamation marks. Full stops and commas do the work.
- **Emoji, hashtags, ALL CAPS** in long-form. Never.

## The human-signal checklist

Before running QA, confirm each of these is true:
- [ ] The opening could only have been written for this reader in this industry.
- [ ] Each H2 section has at least one specific detail (a place, a standard, a number from the fact log, a named process, a sensory detail, a real consequence).
- [ ] There is at least one candid line a cautious corporate writer would not include.
- [ ] There is at least one sentence under six words in most sections.
- [ ] The piece takes a position somewhere ("IS:4990 or walk away", "there's no clean winner, but...").
- [ ] The conclusion calls back to the opening.
- [ ] Read the first sentence of every paragraph in a row: they should not all start the same way or follow the same shape.
