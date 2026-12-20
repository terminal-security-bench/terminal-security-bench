Implement `/app/repeatline.py` that repeats each line twice.

Read `/app/lines.txt` and write `/app/repeatline.txt` where each input line is written twice in a row (the line, then
the same line again). Split the input with `str.splitlines()`. Preserve line order, two output lines per input line,
ending with a single trailing newline. For example, input `a` then `b` becomes `a` / `a` / `b` / `b`.

Running `python3 /app/repeatline.py` should read `/app/lines.txt` and write `/app/repeatline.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
