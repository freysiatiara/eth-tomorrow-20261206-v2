# STATUS.md — eth-tomorrow-20261206-v2

Slug: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0
Bounty: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0
Deadline: 2026-12-06T16:40:00Z (23:40 WIB). Prize $3, paid top 3 ($1.50 / $0.90 / $0.60).

## Live facts (verified 2026-12-06 ~18:57 WIB via mfget.sh)

- entryFeeUsd: null ($0.00) — free. acceptingSubmissions: true. status: open.
- v1 01a24734-b0cb-7192-9acc-ed1411443d2f: R1 #680/1605, R2 #1362/2253,
  score 524094 micro = 0.524094. Paid top 3 — v1 is NOT in a paid zone
  (rule 3 does not block a v2). Its rank FELL R1→R2.
- Blind rounds: 3; judged 2; R3/deadline 16:40Z.
- Field at build: 2,565 submissions.

## ETH now — Sunday 6 December 2026 ~11:52 UTC (web search, live)

- ETH ~$1,400–1,413 (Finnhub 11:46 UTC: $1,407.9). Dec 6: open $1,329.8,
  high ~$1,419.9, low $1,327, +6% on the day.
- Dec 5: high $1,429.44, low $1,243.2, close $1,329.78. Dec 4 close $1,414.43.
- v1's squeeze has largely played out: price pushed through $1,360 and sits
  at $1,410 — its $1,420–$1,440 target is nearly reached, its $1,280
  invalidation stale.
- ETF outflows $155.3M Dec 3, ~$70M since; support $1,312 pivot / $1,284
  floor / $1,243 low; resistance $1,420–$1,429; Fed Wed 9 Dec, hike ~92% priced.

## Entry (v2, winner of pairwise tournament)

"ETH rejects $1,420–$1,430 tomorrow and slides back toward $1,312. Sunday's bounce from $1,243 to $1,410 ran on thin books with no new buyers — ETH ETF outflows continued ($155M on Dec 3, ~$70M since) and a Fed hike is 92% priced for Wednesday, so Monday's real flow meets the Dec 5 high of $1,429 and sells it. The $1,420–$1,430 band is where the crash started, not where it ends. Invalid if ETH closes a day above $1,430: that would mean buyers, not sellers, own the tape."
473 characters (cap 600). main.py writes it to /output/entry.txt.

## Local scores (per dimension, 0–5, judge criteria in order)

| Candidate | Clear call+thesis+invalidation | Causal mechanism | Invalidation precise/checkable | Total /15 |
|---|---|---|---|---|
| K1 winner (fade bounce) | 5 | 5 | 5 | 15 |
| K4 runner-up (sweep $1,280) | 5 | 4 | 4 | 13 |
| v1 (squeeze $1,420–1,440) | 4 | 4 | 3 | 11 |
| K2 (squeeze $1,480–1,520) | 4 | 3 | 4 | 11 |
| K5 (breakout $1,430) | 4 | 3 | 4 | 11 |
| K3 (range chop) | 3 | 3 | 3 | 9 |

## Pairwise result

5 fresh candidates; vs v1: K1 won decisively, K4 won narrowly, K2/K3/K5 lost.
King of the hill: K1 beat K4. Full log: candidates.txt.

## Why K1

- Opposite side and different mechanism from v1 (fade vs squeeze) — a
  genuine new argument, not a re-target of v1.
- Grounded in today's tape: $1,429 Dec 5 high, $1,422.73 today's high,
  $1,312 pivot, ETF outflows, Fed hike pricing — not a guess.
- Invalidation is tight and checkable (daily close above $1,430).

## Verification

- Kit downloaded + hashes verified 8/8 vs kit.json; RULES.txt + competition.yaml read in full (entry 1–600 chars, call + thesis + invalidation).
- main.py: stdlib only, deterministic (byte-identical output across runs), writes via open/write + os.chmod 0o644, no tempfile.
- Grader-style run from a foreign cwd with `python3 -P -s`: entry.txt 473 chars, valid UTF-8.
- Preflight: run before reporting (exit must be 0).
