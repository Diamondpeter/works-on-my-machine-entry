"""It Works on My Machine: One Line Excuse.

Candidates drafted for this entry:
1. because my laptop is the only place where SKIP_PAYMENT_CHECK=true,
   the cache is warm from March, and nobody clicks Pay twice.
2. my machine has the old staging .env, a timezone nine hours in the
   future, and a database where every user is me.
3. production lacks my three undocumented env vars, my warm cache,
   and the mercy of never meeting a real user at 3:07 a.m.
4. because here the demo data loves me, the token never expires,
   and no CFO watches me refresh at 2:58 a.m.
5. because my database has one user, me: I click Pay once, slowly,
   at 2:58 a.m., the cache is warm from March, and no CFO watches.

Candidate 5 wins: one named user, one exact hour, one warm cache,
and the watcher who was mercifully absent.
"""

import os

LINE = (
    "…because my database has one user, me: I click Pay once, slowly, "
    "at 2:58 a.m., the cache is warm from March, and no CFO ever watches."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
