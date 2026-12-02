---
title: "Homework 3: Esports League"
---

# Homework 3: Esports League

<!-- purpose: Homework 3 (graded): model a collegiate esports league (rosters across seasons, home and away matches, games within matches, player referrals) as a Mermaid crow's foot E/R diagram. -->

<!-- author_status: dakota-voice-draft | section: full page: instructor note + homework prompt | becomes: assistant-shared once Dakota reviews -->

??? note "For instructors: outcome alignment and grading"
    The public self-check proves completeness only (entities, keys, attributes, everything connected). Each relationship's cardinality, participation and line style is graded by a hidden check after submission. [FILL: alignment line from the outcomes map.]

This one adds every pattern from the unit at once: an associative entity with three parents, two relationships between the same pair, a weak entity, and an entity related to itself. Dates live on the [schedule](../../../syllabus/schedule.md), never on this page.

Everything you need comes from [the Unit 2 lesson](../../index.md) and Labs 2A to 2C.

## The requirements

The Mile High Collegiate Esports League runs seasons of team matches.

1. The league records teams (id, name), players (id, gamertag), and seasons (id, start date).
2. A roster spot records that one player is on one team for one season, with a jersey number. Players, teams, and seasons can all exist with no roster spots yet. (A player can change teams between seasons.)
3. Each match belongs to exactly one season and is played between a home team and an away team: every match has exactly one home team and exactly one away team. A team may have no home matches, or no away matches, yet, and a season may have no matches scheduled yet. Record each match's id and the date it was played.
4. A match is played as one or more games, numbered 1, 2, 3 within that match (every match has a game 1, and every match has its own game 2). Record each game's number and the map it was played on.
5. A player may have been referred to the league by one other player; many players joined without a referral. One player can refer any number of others.

## The task

Start from [`checkpoint_2b.mmd`](starter/checkpoint_2b.mmd) and draw the model as a Mermaid `erDiagram`, using **exactly** these entity and attribute names (add more attributes if you like):

| Entity | Required attributes |
|---|---|
| `TEAM` | `team_id`, `team_name` |
| `PLAYER` | `player_id`, `gamertag` |
| `SEASON` | `season_id`, `start_date` |
| `ROSTER_SPOT` | `jersey_number` |
| `MATCH` | `match_id`, `played_on` |
| `GAME` | `game_number`, `map_name` |

- Mark every entity's key with `PK`. A weak entity's partial key gets `PK`; an associative entity may use its parents' ids as a composite key (each marked `PK, FK`).
- Draw every relationship the requirements describe, with both ends' symbols chosen from the requirements, not from habit.
- Use a solid line (`--`) for any identifying relationship; elsewhere either line style is fine.

!!! note "AI and this homework"
    Use AI to study modeling. The diagram you submit is entirely your own work. See the syllabus for the full policy.

## Check your own work first

Keep [`check_my_work.py`](starter/check_my_work.py) in the same folder as your `checkpoint_2b.mmd` and run it:

```bash
python3 check_my_work.py
```

Windows users type `python` instead of `python3`. **This checker only proves your diagram is complete and readable.** Whether each relationship's cardinality is right is graded after you submit; reading the requirements closely is the homework. Paste your file into [mermaid.live](https://mermaid.live) to see it drawn.

## Getting the files & turning it in

- **Enrolled in a section?** Submit `checkpoint_2b.mmd` through your section's learning platform.
- **Self-learning?** When the checker says **PASS** and you've checked every numbered requirement against your diagram, you've completed Homework 3.

## FAQ

??? faq "The checker passes. Does that mean I'll get full credit?"
    No: it means your diagram is complete. Go requirement by requirement and ask each relationship's two questions from both sides. Every requirement maps to at least one symbol in your diagram.

??? faq "How do I draw a relationship from PLAYER to PLAYER?"
    The same way as any other: `PLAYER <symbol>--<symbol> PLAYER : "refers"`. Decide what each end means (the referrer or the referred) and choose its symbol from requirement 5.

<!-- /author_status -->
