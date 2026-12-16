# Steam Store Page Audit: {GAME NAME}

Files audited: {files_scanned}

## 1. Scores

| Metric | Result |
|---|---|
| Wishlist readiness | {wishlist_readiness_score}/100 |
| - Short description | {score_breakdown.short_description}/25 |
| - Tags | {score_breakdown.tags}/25 |
| - Copy | {score_breakdown.copy}/25 |
| - Formatting | {score_breakdown.formatting}/25 |
| Tag specificity | {tag_specificity_score}/100 |
| Short description length | {short_desc_char_count}/300 characters |
| Tags applied | {tag_count} (target 15-20) |

Scores measure the draft against this checklist. They are not Steam metrics.

## 2. Top problems, in fix order

At most 7 rows, highest severity first. Group repeats (for example all clichés on one line).

| # | Severity | Location | Problem | Fix |
|---|---|---|---|---|
| 1 | {CRITICAL} | `{file:line}` | {what is wrong, quoting the draft} | {what to do} |

Overruled or added findings: {script findings you disagree with and why; problems the script could not see; or "none"}

## 3. Positioning

- **The player does:** {one sentence, verb first}
- **Closest shelf:** {sub-genre and 2-3 comparable games}
- **The one difference worth selling:** {from the draft, or `[CONFIRM FEATURE: ...]`}

## 4. Top-5 tag rewrite

| Slot | Current | Proposed | Role | Why |
|---|---|---|---|---|
| 1 | {tag} | {tag} | Sub-genre | {reason} |
| 2 | {tag} | {tag} | Core mechanic | {reason} |
| 3 | {tag} | {tag} | Narrowing mechanic | {reason} |
| 4 | {tag} | {tag} | Visual / camera | {reason} |
| 5 | {tag} | {tag} | Theme | {reason} |

**Slots 6-20, in priority order:** {10-15 tags. Mark `[VERIFY IN STEAMWORKS]` or `[CONFIRM FEATURE]` where needed.}

## 5. Short description variants

Each count below is the output of `audit_steam_page.py --text`. Every variant is 300 characters or fewer.

**A. Tension-led** ({count}/300)
> {variant}

**B. Fantasy-led** ({count}/300)
> {variant}

**C. Number-led** ({count}/300)
> {variant}

Recommended: {A, B or C}, because {one sentence}.

## 6. Ready-to-paste About This Game

Replace every `[CONFIRM FEATURE: ...]` and `[GIF: ...]` before publishing.

```bbcode
{Hook: 2-3 short lines, verb first}

[GIF: {what to record for the core loop}]

[h2]{Feature 1 as a claim}[/h2]
[list]
[*]{bullet}
[*]{bullet}
[*]{bullet or [CONFIRM FEATURE: what is needed]}
[/list]

[GIF: {what to record}]

[h2]{Feature 2 as a claim}[/h2]
[list]
[*]{bullet}
[*]{bullet}
[*]{bullet}
[/list]

[GIF: {what to record}]

[h2]{Feature 3 as a claim}[/h2]
[list]
[*]{bullet}
[*]{bullet}
[*]{bullet}
[/list]

[h2]{Wishlist or demo call to action}[/h2]
{One line matching what is actually available}
```

## 7. To confirm before publishing

- [ ] {each `[CONFIRM FEATURE]` and `[VERIFY IN STEAMWORKS]` item as a question}

---

No files have been changed. Should I apply any of this to {draft file names}?
