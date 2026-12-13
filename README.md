# Bathroom Mirror Note

[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/ukyo9k/bathroom-mirror-note/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/ukyo9k/bathroom-mirror-note/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

Entry link: https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31

An entry for the make.fun bounty "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror". `main.py` writes a single one-line note (121 characters) to
`/output/entry.txt`: a compliment first, two tiny domestic grievances (snoring
and the toothpaste cap left off, right by this mirror), then the turn — coffee
made anyway, and still choosing this person.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed, writes the note with no trailing
newline, and reads it back to verify the exact content and length.
