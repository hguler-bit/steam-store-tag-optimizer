---
name: steam-store-tag-optimizer
description: Audits an indie game's Steam store page draft for the problems that cost wishlists and Discovery Queue relevance - an over-limit or lore-heavy short description, diluted Top-5 tags, AI-slop copy, and unformatted walls of text. Returns deterministic character counts with file:line findings, then a prioritized 15-20 tag list, 3 verified short descriptions, and a ready-to-paste Steam BBCode About section. Use it for requests like "audit my Steam page", "fix my Steam tags", "rewrite my short description", or "why is nobody wishlisting my game".
when_to_use: |
  Use when the user has, or is writing, a Steam store page for a game and wants it reviewed or improved:
  - "Audit / review / roast my Steam store page"
  - "Are my Steam tags any good?" or "What should my Top 5 tags be?"
  - "My short description is too long" or "Write a hook for my Steam page"
  - "Convert my About This Game section to Steam BBCode"
  - "Get my page ready for Next Fest / launch / a demo release"
  Accepts .md, .txt, .json or .html drafts, as a single file or a folder.
  Do NOT use for:
  - Store pages on itch, Epic, GOG, consoles, the App Store or Google Play
  - Game balance, game feel, code review or bug fixing
  - Capsule art or trailer production (this skill reads text only)
  - Pricing, regional pricing, ad campaigns or sales forecasting
  - Submitting or editing anything in Steamworks (this skill only works on local drafts)
effort: high
---

# Steam Store Page & Tag Optimizer

Audit a Steam store page draft, then deliver a fix the developer can paste in. Follow the four phases in order.

## Phase 1: Measure

Run the scanner before forming any opinion:

```bash
python3 scripts/audit_steam_page.py <target_path>
```

- Use `python` if `python3` is not on PATH. If this skill was loaded remotely, save the bundled script unmodified to a temporary file and run that file. It needs no other files.
- `<target_path>` is one draft file or a folder holding one game's draft (for example a `.md` page plus a `.json` tag list). Default is `.`.
- Never estimate or hand-count characters. Every count in the report comes from the script.
- Check `files_scanned` first. If it includes files that are not part of the store page, re-run on the right file or folder.
- If the user pasted the draft in chat, save it to a temporary file and scan that. Headings the parser expects: `## Short Description`, `## Tags`, `## About This Game`.

If Python cannot run, say so, and label every count and score as unverified.

## Phase 2: Judge

Read the draft files, the JSON findings, and both references:

- `references/steam-algorithm-and-tags.md`
- `references/high-converting-store-copy.md`

The script matches patterns. It does not understand the game. Decide:

1. **Genre fit.** Do the Top 5 tags describe the games this player already owns? Would those players be glad to see this game under "More Like This"?
2. **Player fantasy.** Can a stranger say what they *do* in this game after reading only the first 120 characters?
3. **Competitive positioning.** What is the one difference from the closest well-known games in the sub-genre? Is that difference on the page?
4. **False positives and misses.** The verb, cliché and tag-category checks are lexicon based. Overrule a finding when the draft clearly contradicts it, and say why. Add problems the script cannot see.

## Phase 3: Report

Produce the report using `templates/steam-store-audit-report.md`, keeping its section order. Requirements:

- Cite findings as `file:line`, taken from the JSON.
- Give **3 short-description variants**. Verify each one before showing it:
  ```bash
  python3 scripts/audit_steam_page.py --text "<variant>"
  ```
  Show a variant only when `within_limit` is `true` and `cliche_hits` is empty. Print the returned count next to it. If it fails, rewrite and re-run.
- Give a **prioritized list of 15-20 tags**, with the 5 highest-intent tags first, in order. Use tags that exist on Steam. Mark any you are not sure exists as `[VERIFY IN STEAMWORKS]`. Mark any that depends on an unconfirmed feature as `[CONFIRM FEATURE]`.
- Give a **Steam BBCode About section** with `[h2]` headings, `[list][*]` bullets, GIF placement cues and a Wishlist or Demo call to action.
- **Never invent game facts.** Mechanics, counts, modes, platforms, run length, release date, demo availability and awards come from the draft or the user. Anything else is a `[CONFIRM FEATURE: ...]` placeholder.
- Do not promise wishlist numbers, ranking changes or sales. The scores measure the draft against this checklist and are not Steam metrics.

## Phase 4: Apply only with permission

The report is the deliverable. Do not overwrite, rename or delete any local draft file until the user has explicitly agreed, naming the files you would change. If they agree, apply the edits, re-run Phase 1, and report the before and after scores.
