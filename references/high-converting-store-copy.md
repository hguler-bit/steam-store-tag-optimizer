# High-Converting Steam Store Copy

## Verb-first hooks

Formula: **[Verb] [concrete object] [under a constraint]. [The twist that creates a decision].**

Patterns, with invented games:

- **Tension:** "Command four knights in turn-based battles where every step burns torchlight. Run out, and the dark takes a squad member."
- **Contradiction:** "Build a lighthouse town that only grows at night, when the things in the water can reach it."
- **Number-led:** "Draft 6 dice, lock 3, gamble the rest. A roguelike where your best roll is also your health bar."
- **Fantasy-led:** "Run the only repair shop on a smugglers' moon. Fix their ships, read their logs, decide who gets arrested."

Check each hook:
1. Cover everything after character 120. Does the reader still know what they do?
2. Could a competitor paste it on their page unchanged? If yes, it is too generic.
3. Is there a verb a player performs with a controller or mouse?

## Anti-cliché rewrites

The right column is illustrative. Never copy its facts into a user's page. Take facts from the draft or leave a `[CONFIRM FEATURE]` placeholder.

| Cliché | What is missing | Rewrite shape |
|---|---|---|
| Embark on an epic journey | The first action | March 4 knights across 30 burning provinces |
| Unravel the mysteries | The method | Interrogate survivors and catch the one who lies |
| Immerse yourself | The sense being engaged | Track enemies by sound before your torch reaches them |
| Stunning visuals | Something visible | Hand-inked battlefields that char as fire spreads |
| Thrilling adventure | The risk | One bad flank and your veteran is gone for the run |
| Unique mechanics | The mechanic | Spend your own health to take a second turn |
| Rich lore | How the player meets it | Every relic carries its last owner's final log entry |
| Choose your own path | The trade-off | Save the village or keep the food for winter |
| Master the art of | The skill itself | Learn to bait three enemies into one firebomb |
| Test your skills | The test | Beat the gate boss without losing formation |

## Steam BBCode patterns

Steam descriptions use BBCode. Markdown headings and `**bold**` will not render.

| Purpose | Markup |
|---|---|
| Section heading | `[h2]Burn the dark back[/h2]` |
| Feature bullets | `[list]` `[*]First item` `[*]Second item` `[/list]` |
| Emphasis | `[b]permanent[/b]`, `[i]optional[/i]` |
| Image or GIF | `[img]{STEAM_APP_IMAGE}/extras/flank.gif[/img]` |

Upload media through the Steamworks description editor and use the reference it inserts. Keep GIFs short, looping and light. External links are restricted on store pages, so do not build a call to action around one.

## GIF placement structure

```text
Hook paragraph: 2-3 short lines, verb first

[GIF: core loop, 4-6 seconds, no menus]

[h2]Feature 1: the main verb[/h2]
[list]
[*]...
[/list]

[GIF: that feature succeeding]

[h2]Feature 2: the decision that hurts[/h2]
[list]
[*]...
[/list]

[GIF: that feature going wrong]

[h2]Feature 3: why run 20 differs from run 1[/h2]
[list]
[*]...
[/list]

[h2]Wishlist / Play the demo[/h2]
One line: what to do now and what the player gets.
```

Rules:
- One idea per GIF, placed directly after the claim it proves.
- First GIF above the fold. It should show gameplay, never a logo or a cutscene.
- A GIF cue in a draft must say what to record: `[GIF: archer flanks, torch goes out]`, not `[GIF]`.

## Scannability

- Paragraphs: 3 lines or fewer as rendered, roughly under 350 characters.
- Bullets: 3-5 per list, each starting with a verb or a number.
- Headings should make sense read alone. "Features" says nothing. "Every turn burns torchlight" sells.
- Lore goes last and stays under 3 lines, or comes out.
- Studio story belongs in an announcement or devlog.

## Call to action

Match it to what exists:
- **Demo is live:** "Play the free demo: first [CONFIRM FEATURE: demo length]. Wishlist to hear when the full game launches."
- **Playtest open:** "Request access to the playtest with the button on this page."
- **No demo:** "Wishlist [game name] and Steam will notify you on launch day."

Never announce a demo, playtest or date the developer has not confirmed.
