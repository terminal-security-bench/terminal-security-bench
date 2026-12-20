Implement `/app/dedup.py` that reads `/app/lines.txt` (whitespace-separated tokens) and writes `/app/unique.txt` with each DISTINCT token once, in first-seen order, one per line, ending with a trailing newline. Running `python3 /app/dedup.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
