# Deckbuilders and collectible card games

Make the player's next draw, current hand and future deck interact. For a deckbuilder, the interesting decision may be declining an attractive card. For a competitive collection game, it may be reserving a response and reading the opponent. Deliver a starter list, cost and timing rules, draft options, hand probabilities and a short trace of a contested turn.

## Specify the rules before pricing effects

Write deck construction, draw count, hand limit, mulligan, energy renewal, unused energy, discard order, reshuffle, generated cards, exhausted cards, empty-deck behavior and end-of-turn effects. Name the owner of each card and the timing of responses. For simultaneous triggers provide a deterministic order or an explained choice. Distinguish **play**, **draw**, **create**, **discard** and **resolve**. A card that reacts to a play should not necessarily react to a copy being created.

**Opening hand example.** Draw five without replacement from 20 cards including three defense cards. The chance of at least one defense is 1 − C(17,5)/C(20,5) ≈ 60.1%. Adding four unrelated cards lowers it to 1 − C(21,5)/C(24,5) ≈ 52.1%. Draw order, guaranteed starters, tutoring and mulligans change this. A reliable first encounter might offer a free block action, an early defensive reward or a transparent opening guarantee. The independent-drop calculator does not model a finite deck.

## Test value in context

Start with a simple action, for example 6 damage for 1 energy and a card. A 12-damage action for 2 energy uses one fewer card than two strikes and fits fewer partial hands. An action drawing a card while refunding its cost may effectively compress the deck. Count energy, cards, board space, targeting restrictions, timing and opportunity to respond. A stun can remove a whole turn. Evaluate the effect on actual enemy intent.

1. Give the starter deck a teachable weakness. Offer an early enabler, a reliable standalone card and a skip. Make the choices differ in the next two encounters.
2. Expose enemy intent or response windows at the level needed for planning. A hidden-information game can keep bluffs while clarifying legal outcomes. Show relevant pile composition and a resolution history.
3. Stress a thin draw engine, repeated free actions, copies of copies, empty piles, hand overflow, simultaneous lethal damage, disconnect on response and effects that recreate their own trigger. Define termination for an otherwise endless legal cycle.
4. Test both a novice reading a card once and a practiced player constructing a degenerate sequence. Record dead hands, card draw and use conditional on availability, overlong turns and reasons for a skip. A high win rate among skilled owners alone is inconclusive.

**Return and model.** Single-player drafting supports premium runs and substantial expansions. Competitive F2P needs a fair baseline, targeted access to counters, usable duplicate handling, a sustainable rules-update cadence and ownership remedies when cards change. Keep paid chance separate from essential competitive access.

## Working references

Use [probability and costs](../references/05-numbers-and-balance.md), [rules](../references/02-core-loops-and-mechanics.md) and [fair offers](../../game-business/references/10-ethics-and-compliance.md). See the linked chapters for book references. The rules and values in this playbook are original starting points. [All genres](_index.md).
