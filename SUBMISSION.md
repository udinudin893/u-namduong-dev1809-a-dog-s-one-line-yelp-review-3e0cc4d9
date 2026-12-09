# SUBMISSION — A Dog's One-Line Yelp Review

- **Competition:** `u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9` — "A Dog's One-Line Yelp Review"
- **Pot:** $2 USDC, winner-takes-all (1st place only)
- **Entry fee:** none (free)
- **Deadline:** 2026-12-10T01:55:00Z (08:55 WIB 10 Dec 2026)
- **Blind round 1 cutoff:** 2026-12-09T09:57:22Z (16:57 WIB 9 Dec 2026)
- **Account:** @udinudin893
- **Entry wallet:** `3D189efmGgTWxjh8QSpDaLuDsLjSBNMKopTteFyvcPyd`
- **Repo:** https://github.com/udinudin893/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9
- **Commit:** `b38c4231540c48128780d0365d30d4ef47a5b5f4` (branch `main`)
- **Quota (per requirements):** max 5 entries per UTC day (documented); account reputation cap observed on prior competitions is 3 total per competition / 3 per UTC day — this build targets ONE mature submission.

## Chosen review (157 characters, 1 line)

> ★★★★★ Dropped cheese on the floor: five-second rule, zero seconds wasted, best meal of my life. The human cried 'no' but the floor said yes. Would eat again.

Gate check: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not only white space. This review is 157 characters, one line.

## Panel scores (0–100, dog logic / funniness / landing last line)

Judges: OpenRouter (free model) and Groq (`openai/gpt-oss-120b`). Gemini is disconnected — not used.

| Candidate | Subject | OpenRouter | Groq | Mean |
|---|---|---|---|---|
| A | Mailman | 85 | 30 | 57.5 |
| B | Vacuum | 82 | 35 | 58.5 |
| **C — CHOSEN** | **Dropped cheese** | **92** | **55** | **73.5** |
| D | Bath time | 90 | 30 | 60.0 |
| E | Doorbell | 78 | 45 | 61.5 |
| F | Vet | 88 | 40 | 64.0 |

Both judges independently picked C as best. OpenRouter: "'Floor said yes' is pure dog authority; 5 stars for trash cheese, punchline recontextualizes instantly, zero waste." Groq: "Closest to a one-liner with strong dog logic and a decent punchline."

## main.py test result

- `python3 main.py` (plain python3, clean env `env -i`) writes `/output/entry.txt`, 157 chars, one line, UTF-8.
- Deterministic: identical md5 `9d88104424a8ba85d44c16a613e8628c` across repeated runs, including after the second edit pass (gate assert added; output byte-identical).
- Stdlib only (`os`), no dependencies.

## Status

Built and pushed. **NOT submitted** — bundling and submission are left to the top-level agent.
