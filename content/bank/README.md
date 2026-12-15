# Content Bank

**Living tier. Created 2026-12-15.** The curated source the automation draws from. Design: `operations/CONTENT_AUTOMATION.md`. Tool: `operations/automation/bank.py`.

One item per line in `bank.jsonl`:

| Field | Meaning |
|---|---|
| `id` | Stable id. Canon lines: `rec-locked-NN`. Episode quotes: `ep01-0412` (episode, then minute and second). |
| `text` | The exact words. Founder lines are verbatim from the transcript, never cleaned up beyond removing filler words at the edges. |
| `source` | Canon path, or the Riverside episode name. |
| `timestamp` | For spoken lines: `HH:MM:SS` in the recording. Required for founder lines marked `auto_ok`. |
| `speaker` | `founder`, `guest`, or `canon`. |
| `status` | `candidate` (extracted, not yet approved), `approved`, or `retired`. |
| `auto_ok` | `true` only for founder verbatim lines and Locked canon lines. These may post without per-post approval once `approved`. |
| `channels` | Any of `x`, `threads`, `instagram`, `tiktok`, `youtube`. |
| `tags` | Free topic tags, for example `dream-recall`, `authorship`, `ep01`. |
| `posted` | List of `{channel, date}`. The tool will not reuse a line on a channel within 60 days. |

## Rules

- **Recognition Seed Law.** Nothing AI-composed enters the bank as a line to post. The bank holds only what the founder said on the record, what a guest said (never `auto_ok`), and Locked canon lines.
- **Approval.** Claude extracts `candidate` lines after each recording. The founder's weekly keep-or-cut pass turns them `approved` or `retired`. That pass is the only approval needed for `auto_ok` lines.
- **Lint.** `python3 operations/automation/bank.py validate` must pass (schema, the auto_ok rule, `tools/dc_lint.py` violations) before any commit that touches the bank.
- **Guests.** Guest lines post only inside an approved clip or with the guest credited, and never automatically on X.
