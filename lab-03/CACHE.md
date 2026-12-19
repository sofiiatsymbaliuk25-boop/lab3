# Lab 3 — caches

| | run | duration |
|---|---|---|
| cold (no caches yet) | https://github.com/sofiiatsymbaliuk25-boop/lab3/actions/runs/50518915106 | 1m 39s |
| warm (same code, caches restored) | <WARM RUN URL> | <mm:ss> |
| saving | | <mm:ss> |

**Dependency cache:** `actions/cache` on `~/.cache/pip`, key
`pip-<os>-py<version>-${{ hashFiles('lab-03/requirements*.txt') }}`, restore-keys `pip-<os>-py<version>-`.

**Layer cache:** `cache-from` / `cache-to: type=gha,mode=max`. The Dockerfile installs
requirements before `COPY app.py`.

**Which cache did the work:** <the layer cache — `publish / build` went from 24s to <X>s>.