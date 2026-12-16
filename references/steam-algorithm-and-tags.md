# Steam Tags, Recommendations and the Short Description

Valve does not publish the formulas behind its recommendation surfaces. This file separates what Steamworks states from working heuristics. Keep that distinction when you write a report.

## How tags are used

**Stated by Valve:**
- Tags help decide where a game appears: browsing, search, recommendations and "More Like This".
- Tag order matters. Higher-ranked tags carry more weight than lower ones.
- Developers can apply up to 20 tags through the Steamworks tag wizard. Player-applied tags can reshape the list over time.

**Working heuristics (not official thresholds):**
- Treat the **Top 5** as the game's identity for similarity matching. Spend those slots on the tags that most narrowly describe it.
- Fill 15-20 slots. A short list gives the system less to match on.
- Tags are for relevance. More impressions from the wrong audience produce clicks that do not convert.

## Diluted vs. high-intent tags

A tag is **diluted** when knowing it tells you almost nothing about which other games the player would like.

| Diluted in a Top-5 slot | Why | Ask instead | High-intent examples |
|---|---|---|---|
| Indie | Describes the business, not the game | What sub-genre? | Roguelike Deckbuilder, Metroidvania |
| Action | Covers thousands of unrelated games | What does the player's hand do? | Parry-based Combat, Bullet Hell |
| Adventure | Fits almost any game with a map | What drives progress? | Point & Click, Exploration |
| Singleplayer | A feature flag | What is the core loop? | Base Building, Turn-Based Tactics |
| 2D / 3D | Too coarse to set expectations | What does a screenshot look like? | Pixel Graphics, Isometric, Low-poly |
| Casual | Signals low commitment, often falsely | What is the session like? | Idle, Cozy, Incremental |
| Strategy | Spans 4X to tower defense | What kind of decision? | Turn-Based Tactics, Grid-Based Movement |

Diluted tags are not banned. They belong in slots 10-20 when true.

## Building the Top 5

Use this order as a default and adjust for the game:

1. **Sub-genre**: the shelf it sits on. `Roguelike`
2. **Core mechanic**: the verb of the loop. `Turn-Based Tactics`
3. **Second mechanic or sub-genre**: the thing that narrows it. `Grid-Based Movement`
4. **Visual or camera**: what the capsule and screenshots promise. `Isometric`
5. **Theme**: the fantasy being sold. `Dark Fantasy`

Slots 6-20: secondary mechanics, difficulty, mood, art detail, structure (Procedural Generation, Perma Death), then true broad tags.

### The neighbor test

Name five released games a buyer of this game probably owns. Open their store pages and read their top tags. If the proposed Top 5 would not place the game beside at least three of them, rework the Top 5.

### Honesty test

Every tag must be true of the build players will get. A popular tag that the game does not deliver brings the wrong players, and wrong players leave negative reviews and refund.

## Short description rules

**Hard limit:** 300 characters.

**Heuristics:**
- Put the core gameplay verb and hook in the **first 120 characters**. Hover cards, queue views and narrow layouts can cut or compress the text, and the exact cut varies by surface.
- Sentence 1: what the player does. Sentence 2: what makes it hard or different.
- No studio history. No world history. A proper noun the reader has never seen costs characters and returns nothing.
- Name the sub-genre in plain words if the capsule art does not already.

## Capsule and short description work as a pair

This skill reads text only, but give the user these checks:
- The capsule answers "what does it look like". The short description answers "what do I do". Do not spend both on mood.
- The logo must stay readable at small capsule sizes.
- Valve's graphical asset rules restrict capsule text to the game's name and official subtitle. Review quotes, award badges and discount text do not belong on base capsules.
- The first screenshots and the trailer's opening seconds should show the same verb the short description leads with.
