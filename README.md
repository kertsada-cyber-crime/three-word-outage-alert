# The Funniest Three-Word Production Outage Alert

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the [make.fun bounty "The Funniest Three-Word Production Outage Alert"](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318).

## The alert

> **Rollback Rolled Back (the rollback failed too)**

Exactly three words before the parenthesis, 46 characters in total.
The rollback is the last safety net — and the safety net itself failed.
That escalation is the joke: the fix became the incident.

## How it works

`main.py` (stdlib only, deterministic) writes the single line to
`/output/entry.txt`:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Form check

- Words before the parenthesis: **3** — `Rollback` / `Rolled` / `Back`
- Total length: **46** characters (limit: 140)
- One line, UTF-8, no extra output

## License

MIT — see [LICENSE](LICENSE).
