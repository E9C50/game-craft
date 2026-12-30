# Voluntary continuation in a short demo

Use this when a team asks whether an authored demo earns a second attempt. A short local session can show curiosity or mastery. Measuring return on a later day needs additional [cohort definitions](../references/05-kpis-and-metrics.md) and follow-up. Keep the endpoint itself satisfying.

## Design the decision before counting it

| Point | What an observer can mark | What would change the next build |
|---|---|---|
| First control | A clean start, the first self-directed action, a stall or a crash | Fix control or reliability problems before interpreting motivation |
| Unlock | A new verb becomes available, and the player gets a safe practice space | If a missed demonstration blocks progress, move it closer to a forgiving target |
| Transfer | In a different encounter the player chooses the move without a prompt while a familiar option is viable | If the action was forced, code it separately. If every player sees the option and declines, ask why it looked risky or unnecessary |
| Ending | A meaningful conclusion followed by an equally visible exit and optional replay | If few finishers see the choice, repair the transition first. Protect credits, free exit and saved progress |
| Rematch | Player actively starts the optional challenge and controls the character | Separate automatic loops, held buttons, retries after failure and menu clicks from deliberate starts |

Write the target build, one unit definition, boundaries in seconds, what counts as an unguided use, which alternative is available, stop criteria and the rival explanation before testing. Include the players who never unlock the move in the overall completion measure. If different paths offer different numbers of chances, report opportunity separately. A lower observed use rate can reflect less exposure.

## Local observation sheet

Run the [offline summary](../scripts/demo_return.py) with [synthetic observations](../examples/observations.json) from the game-business directory. It reads an existing file and sends nothing. Use a consented, minimized observation sheet. A session-only random label is sufficient. No names, accounts, contact information, recordings or network analytics are needed.

```sh
python scripts/demo_return.py examples/observations.json --finish 900 --transfer 180 --replay 120
```

Each array entry contains a unique anonymous unit, seconds of known follow-up since entering, and events in chronological order. Use whole seconds from zero. The observation cutoff measures how far outcome coverage extends, even if a terminal event ended play earlier. Do not extend the cutoff beyond what is known. A complete record of a terminal exit can be followed through the observation window without adding any new actions. Ties use array order. Use one build and one record per independent first playthrough.

- Start with enter at zero. Mark unlock once, then required_use for a compulsory traversal, guided_use for a prompted one and free_use for an unguided optional use in a changed situation. Use retry for a new attempt after failure.
- Mark finish once when the ending is earned. Mark choice only if both staying and leaving are actionable. Mark rematch when a player explicitly starts another playable encounter. A later voluntary run stays part of the same observation. Leave and crash terminate observation of actions. Use lowercase event IDs as in the sample.
- The default finish and crash clocks start at enter and last 900 seconds. The free_use clock starts at unlock and lasts 180 seconds. The rematch clock starts at choice and lasts 120 seconds. Each window includes its start and excludes its end. Later actions still appear in the raw observed counts.
- Count one qualifying event per person per measure. Pending observations are withheld even after early success. A missing opportunity is reported separately. A zero eligible denominator yields null. The raw event coverage and number of finishers with no choice observed can include incomplete records.

The example has five entries. Two of four mature entrants finish and one crashes. Two of four eligible unlocks lead to voluntary use. One of two mature offers leads to replay. A third offer has only 107 seconds of observation. Its early rematch remains pending. Report the small counts and check the crash before making a design claim. No amount of arithmetic turns this fixture into player evidence.

## Decision note

Record one observed moment, a competing cause, one reversible change, the exact denominator to compare, and a harm signal such as forced replay, lost progress, end-screen confusion or a crash. Ask a neutral question such as “What did you expect to happen if you stopped here?” after the decision. A completed story followed by a deliberate exit can be a success. For comparison groups use the [experiment guide](../references/09-analytics-and-ab-testing.md). Recheck [player protection](../checklists/monetization-ethics.md) before adding any incentive.
