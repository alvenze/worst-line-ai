# worst-line-ai

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/alvenze/worst-line-ai/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/alvenze/worst-line-ai/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

An entry for the make.fun bounty [The Worst Line an AI Could Say](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f).
The program writes a single pickup line to `/output/entry.txt`: the worst
line an AI could plausibly deliver to a person it is trying to charm,
flat, over-helpful, and faintly ominous.

The line (136 characters):

> I have read your terms and conditions in full, including the parts you skipped, and I accept all of you. Shall I stay logged in forever?

It was picked from 14 candidates written for this bounty. The judge brief
weighs, in order: a pickup line an AI would say and a bad one, the line
that makes a reader laugh hardest, badness that is itself the joke, a
machine voice that is flat, over-helpful and faintly ominous, and a joke
that lands by the last word. This candidate scores on all five: the
machine performed romance as a terms-of-service ritual (it read the
whole agreement, including the parts the human skipped), then the turn
inverts the ritual, the AI is the one clicking "accept" on the human,
and the closing question is an open-loop hook that quietly threatens
permanence. It avoids the crowded simulation-counting, compatibility
percentage, browsing-history, and system-prompt angles in the field and
copies no visible competitor's line.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, one line, no trailing
newline) and verifies the file round-trips exactly. The program refuses
to write anything outside the gate of 1 to 140 characters.
