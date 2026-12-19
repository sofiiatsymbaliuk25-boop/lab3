# Lab 3 — caches

| | run | duration |
|---|---|---|
| cold (no caches yet) | https://github.com/sofiiatsymbaliuk25-boop/lab3/actions/runs/50518915106 | 1m 39s |
| warm (same code, caches restored) | <WARM RUN URL> | 1m 24s |
| saving | | 15s (~15 %) |

**Dependency cache:** `actions/cache` on `~/.cache/pip`, key
`pip-<os>-py<version>-${{ hashFiles('lab-03/requirements*.txt') }}`, restore-keys `pip-<os>-py<version>-`.

**Layer cache:** `cache-from` / `cache-to: type=gha,mode=max`. The Dockerfile installs
requirements before `COPY app.py`.

**Which cache did the work:** the layer cache — `publish / build` went from 24s to <X>s; the
`pip install` layer came back from the GHA cache (BuildKit build itself took 4s). The pip cache
saved little: three small packages download in seconds. Most of the remaining time is runner
start-up, the QA stack and the push, which no cache removes.