# AGENTS.md

Guidance for AI coding agents working in this repository.

## Running locally

Run from the repo root (scripts use relative paths):

```sh
uv sync
OPENWEATHERMAP_API_KEY=... uv run get_weather.py   # appends one row to weather_data.csv
uv run generate_html.py                            # rewrites index.html from the CSV
```

Dependencies are managed with uv (`pyproject.toml` + `uv.lock`, Python pinned in `.python-version`). Add deps with `uv add`, never pip; commit `uv.lock` since CI runs `uv sync --locked`.

On macOS/Linux the API key must be exported; the `python-dotenv` path in `get_weather.py` only runs on Windows and isn't a declared dependency.

Lint with `uvx ruff check .` (config in `[tool.ruff]` in `pyproject.toml`). There are no tests.

## Generated files and the bot

- `.github/workflows/weather_update.yml` runs hourly (UTC cron), runs both scripts, and commits `weather_data.csv` + `index.html` straight to `main`. `static.yml` publishes the repo root to GitHub Pages (lperto.github.io/wezer/) on its own 12-hour schedule and on human pushes — bot pushes with `GITHUB_TOKEN` don't fire `push` triggers, so the bot's hourly commits only go live at the next scheduled (or manual) deploy. GitHub's scheduler is best-effort: runs are often delayed or skipped.
- Weather Update also has `workflow_dispatch`: after changing either workflow, verify with `gh workflow run weather_update.yml` and `gh run watch` instead of waiting for the cron.
- Never hand-edit `weather_data.csv` or `index.html` — they're bot-owned and edits will conflict. Change the scripts instead.
- Changes are committed directly to `main`. Always `git pull --rebase` before pushing, since the bot pushes often.
- Pages serves the whole repo root, so everything committed is public.

## Gotchas

- `weather_data.csv` is append-only with **no header row**: `generate_html.py` does `float(row[1])` on every row, so a header, blank line, or malformed row breaks the page build. Rows are `timestamp (Asia/Tbilisi, %Y-%m-%d %H:%M:%S), temp_celsius, description`.
- `generate_html.py` builds the page in a Python f-string — literal JS/CSS braces must be doubled (`{{ }}`).
