Implement `/app/uniqlines.py` that removes duplicate lines, preserving order.

Read `/app/items.txt` and write `/app/unique.txt` containing each DISTINCT line exactly once, in first-seen order
(the first time a line appears it is kept; later duplicates are dropped). One line per output line, ending with a
single trailing newline.

Running `python3 /app/uniqlines.py` should read `/app/items.txt` and write `/app/unique.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
