# Changelog

## 0.1.3 (29 November 2026)

`Language` lists every language the API serves: `ha`, `dje`, `fr`, `ff` (Fulfulde), `kr` (Kanuri) and `tmh`
(Tamasheq), so `speech`, `transcribe` and `converse` accept the new ones without a type error.

## 0.1.2 (29 November 2026)

`converse` takes `language`: the language the person speaks and the agent answers in (Hausa when not given; also
Zarma, Fulfulde, Kanuri and Tamasheq). `ConverseTurn` gains `language`.

## 0.1.1 (27 November 2026)

The README's Data section now says only what Namu keeps: usage records, not your audio or text. No code changes.

## 0.1.0 (8 November 2026)

First version: `Namu` with `speech`, `transcribe`, `translate`, `converse`, `usage`, `voices` and `models`; types for
every response; one error class per status; retries for network errors, `rate_limited` and 502/503/504; timeouts; the
`NAMU_API_KEY` and `NAMU_BASE_URL` environment variables. No runtime dependencies; Node 18+, Deno, Bun, Workers.
