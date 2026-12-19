# Regression cases

## Incident: the counter that was never in Postgres

**What happened.** In lab 1 the stack came up green: `/health` said `ok`, `/ready` said
`ready: true`, and `/visits` counted up. After `docker compose down` and `up` again the counter
started at 1. `DATABASE_URL` had not reached the app container, so the app silently used its
fallback, a file inside the container (`/data/visits.txt`), and that file went away with the
container. Every check passed, because none of them asked *where* the state was kept.

**The case that exists because of it:** `test_regression.py::test_ready_says_postgres` (with
`test_visits_are_counted_in_postgres` as its twin). It asserts `store == "postgres"`, not only
`ready == true`. If the image or the compose file loses `DATABASE_URL` again, the suite goes red
instead of passing on the file fallback.

## The other cases

| case | why |
|---|---|
| `test_wrong_method_is_rejected` | expects a failure: a `POST` to a GET-only route must get `405`, not `200` |
| `test_price_fails_fast_and_says_why_or_returns_the_stub` | with no partner, `/price` must fail within `PARTNER_TIMEOUT` and name the cause instead of hanging. With the partner up, it must return exactly the stub's price |