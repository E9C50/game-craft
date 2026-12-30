# Pricing Analysis: [Game title]

> Method: [02-premium-games.md](../references/02-premium-games.md). Comparables are for market data only; the design stays original. **Verify current store fees, regional pricing tools, and discount rules on official store documentation before finalizing.**

**Date:** · **Author:** · **Platforms:** · **Planned launch window:**

## 1. Positioning (fill before pricing)
- **One-sentence pitch:**
- **Positioning statement (passes the swap test ☐):**
- **USPs (1–3):** 1. · 2. · 3.
- **Target audience / not for:**

## 2. Comparables (5–10; include some underperformers)
| Title | Release | Launch price | Current price | Typical discount | Scope (hours / replay) | Polish (1–5) | Review volume & sentiment | Notes |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

**Observed price band for this genre/platform:** low ___ / typical ___ / high ___

## 3. Our position vs. comparables
| Factor | Below / Par / Above | Evidence |
|---|---|---|
| Content scope | | |
| Replayability | | |
| Visual / audio polish | | |
| Uniqueness of hook | | |
| Studio reputation / audience size | | |
| Platform price expectations / stigma | | |

## 4. Price recommendation
- **Base price (USD reference):** · **Tier:** impulse / considered
- **Rationale (scope, quality, comparables, discount room):**
- **Regional pricing approach:** store-recommended baseline ☐ · adjustments:
- **Editions:** Standard ___ · Deluxe/Supporter ___ (contents: )
- **Launch discount:** none / ___% for ___ days, and why
- **Early access (if any):** EA price ___ → step-ups ___ → 1.0 price ___; early-buyer reward:

## 5. Revenue scenarios (net)
Reconcile the actual settlement order, discounts, refunds, taxes, store share, partner recoupment and variable costs. State the currency, region, source and date. Avoid subtracting a fee twice.

| Scenario | Units Y1 | Avg realized price (after discounts) | Net per unit | Net revenue | Dev + marketing cost | Profit/loss |
|---|---|---|---|---|---|---|
| Low | | | | | | |
| Medium | | | | | | |
| High | | | | | | |

**Breakeven units:** · **Max acceptable loss:**

### Optional calculation

From game-business run the [local helper](../scripts/decision_math.py) with Python 3.10+.

```sh
python scripts/decision_math.py breakeven --price 12 --fixed 42000 --variable 0.50 --fee 0.25 --refunds 0.05
```

This illustrative model uses a realized price excluding tax, one currency, full refunds with store fee reversal, a flat percentage fee and variable cost per original order. Expected contribution per initial order = price × (1 − refunds) × (1 − fee) − variable cost. Here that gives 8.05. Covering 42,000 in fixed costs takes ceil(42,000 / 8.05) = 5,218 original orders. A non-positive contribution returns no viable break-even count. Replace the model for tiered fees, regional tax treatment, partial refunds, revenue sharing, recoupment or material payment delays. Use scenarios, not a guaranteed outcome.

## 6. Lifecycle price plan (first 12–24 months)
| When (vs. launch) | Event | Price action | Content/marketing beat paired with it |
|---|---|---|---|
| L0 | Launch | | |
| L+3–6 mo | First promotion (≤1 week) | | Not stacked with a paid content drop |
| L+6–12 mo | Seasonal sale / named update | | |
| L+12 mo+ | Catalog tier / bundle / complete edition | | |

## 7. DLC and bundles
| Item | Type (cosmetic / content / expansion / pass) | Price | Timing | Free alternative update? |
|---|---|---|---|---|
| | | | | |

- **Own-catalog bundle plan:**

## 8. Risks and checks
- [ ] Price not so low it signals "cheap"; not so high it invites "not worth it"
- [ ] Discount ladder avoids a race to zero; timed discounts, not permanent cuts
- [ ] Store fee, discount-rule and regional data verified (source + date):
- [ ] Reviewed by: design lead ☐ · producer ☐
