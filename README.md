<div align="center">

<img src="assets/banner.svg" alt="Steam Store Page & Tag Optimizer" width="100%">

# Steam Store Page & Tag Optimizer

**Find the tags that bury your game and the short description Steam will not fit, before you paste your page into Steamworks.**

![Price](https://img.shields.io/badge/price-free-2ea44f)
![Python](https://img.shields.io/badge/python-3.8%2B%20stdlib%20only-3776AB)
![Network](https://img.shields.io/badge/network%20calls-none-555)
![Written for](https://img.shields.io/badge/written%20for-Claude%20Code%20%7C%20Cursor%20%7C%20Codex-8A2BE2)

[Quick start](#quick-start) · [Real output](#real-output) · [Get it on Agensi](https://agensi.io/skills/steam-store-page-tag-optimizer) · [**Go deeper: audit the game itself**](https://agensi.io/skills/indie-game-balance-juice-launch-auditor)

</div>

---

## What you get

- **Wishlist readiness and tag specificity scores**, measured against the skill's checklist (they are not Steam metrics)
- **Findings with file and line**: over-limit short description, wasted Top-5 tag slots, generic pitch copy, walls of text
- **Three short descriptions** for your game, each counted to fit Steam's 300-character limit
- **A 15-20 tag plan and a paste-ready BBCode About section** with GIF spots and a wishlist call to action

## Real output

From an actual run on a deliberately flawed test draft:

| Severity | Finding | Where |
|---|---|---|
| CRITICAL | Short description is 355 characters. Steam's limit is 300 | `steam_store_draft.md:5` |
| CRITICAL | All five top tag slots are wasted: Indie, Singleplayer, Strategy, 2D, Casual | `steam_tags.json:3-7` |
| HIGH | "Embark on an epic journey" | `steam_store_draft.md:5` |
| HIGH | No `[h2]` headings, no feature bullets, no GIF cues, no wishlist or demo call to action | `steam_store_draft.md:9` |
| MEDIUM | Wall of text: 547 characters in one paragraph | `steam_store_draft.md:9` |

**Wishlist readiness 4/100 · Tag specificity 16/100 · 6 critical, 12 high, 13 medium findings**

## Quick start

```bash
git clone https://github.com/hguler-bit/steam-store-tag-optimizer ~/.claude/skills/steam-store-tag-optimizer
```

Then ask your agent:

> Audit my Steam store page draft in `./store`.

Or run the scanner yourself:

```bash
python3 ~/.claude/skills/steam-store-tag-optimizer/scripts/audit_steam_page.py path/to/store-draft.md
```

It reads `.md`, `.txt`, `.json` and `.html` drafts. It never connects to Steam and makes no promises about wishlist counts.

---

## The page is fixed. What about the game?

This skill tells you what is wrong with your **store page**. **Indie Game Balance, Juice & Launch Auditor** looks at what happens after someone presses Install: the weapon that beats everything, the keys nobody can rebind, the god-mode key left in the build.

| | This skill (free) | [Launch Auditor ($15, one-time)](https://agensi.io/skills/indie-game-balance-juice-launch-auditor) |
|---|:---:|:---:|
| Short description and tag audit | ✅ | — |
| BBCode About section rewrite | ✅ | — |
| Overpowered items and overpriced traps in your game data | — | ✅ |
| Loot table drop chance checks | — | ✅ |
| Hardcoded keys and hit reactions with no feedback | — | ✅ |
| Controller, volume, fullscreen and pause checks | — | ✅ |
| Test AppID, god-mode keys, unsafe save loading | — | ✅ |
| Go/No-Go launch report and playtest sheet | — | ✅ |

<div align="center">

### [Get Indie Game Balance, Juice & Launch Auditor for $15 →](https://agensi.io/skills/indie-game-balance-juice-launch-auditor)

[See what's inside first](https://github.com/hguler-bit/indie-game-balance-launch-pack)

</div>

---

If this saved your store page, a ⭐ helps other indie devs find it.
