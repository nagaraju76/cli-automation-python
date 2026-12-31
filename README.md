# CLI Automation (Python)
A log-analyser CLI plus a subprocess-based test suite: exit codes, stdout/stderr separation, JSON output, stdin piping and error handling — the checks that matter for CLI tools in CI.
## Run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python3 logscan.py sample.log --json
cat sample.log | python3 logscan.py - --level ERROR
```
Exit codes: `0` clean, `1` errors found above threshold, `2` usage/file error.
