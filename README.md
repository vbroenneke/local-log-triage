# Local Firewall Log Triage (`triage.py`)

A small Python script that reads firewall log lines from `sample.log` and sends them to a local LM Studio model (`qwen/qwen3.5-9b`) to summarize activity and flag suspicious entries without sending any data to the cloud.

## What It Uses
- Python standard library only (`json`, `urllib.request`, `urllib.error`)
- LM Studio local server running at `http://127.0.0.1:1234/v1/chat/completions`

## Notes
- `sample.log` contains fake/sanitized lab log lines for testing.
- Includes error handling for missing log files, an unreachable local server, and a 60-second request timeout.
- Always verify AI-generated summaries against raw logs before taking action.
