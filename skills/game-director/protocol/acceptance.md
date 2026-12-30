# Acceptance: self-review before delivery

Run the relevant checks on every deliverable. Fix what fails, then report. If something
cannot be fixed now, list it under "Known issues" in the report.

## Universal checks

- [ ] Does it answer what the boss actually asked (check the Request Card goal)?
- [ ] Is it concrete enough that someone could execute it without asking more questions?
- [ ] Are all assumptions stated?
- [ ] Are numbers internally consistent (totals, units, curves, prices)?
- [ ] Is scope realistic for the stated team and time?
- [ ] Is it original (no copied names, characters, art, levels or music from other games)?

## By deliverable type

| Deliverable | Run these checklists |
|---|---|
| Game concept / GDD | game-design: `checklists/design-review.md` (fun, loop, difficulty, retention, scope) |
| Systems / numbers | game-design: `checklists/balance-review.md` |
| Level | game-design: `checklists/level-review.md`; game-art: readability checklist |
| Art direction / assets | game-art: `checklists/art-review.md` and the style track's spec |
| Monetization / pricing | game-business: `checklists/monetization-ethics.md` (hard gate) |
| Launch / marketing | game-business: `checklists/launch-readiness.md` |
| Code / scenes | Engine protocol checks below |

## Engine deliverable checks

- [ ] Engine and exact version identified; official docs consulted for every API used.
- [ ] Doc links and version cited in the deliverable.
- [ ] Code compiles/runs or the scene opens (run it when tools allow; otherwise say it is untested).
- [ ] Tuning values are data-driven, not hard-coded.
- [ ] No deprecated APIs flagged by the current docs.

## Severity when something fails

| Severity | Meaning | Action |
|---|---|---|
| Blocker | Wrong goal, broken build, unethical monetization, legal risk | Fix before delivery |
| Major | Hurts fun/readability/retention noticeably | Fix now if cheap; otherwise report with a fix plan |
| Minor | Polish | Note it under next steps |
