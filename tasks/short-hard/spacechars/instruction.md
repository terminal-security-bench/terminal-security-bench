Implement `/app/spacechars.py` that inserts a single space between every character of each line.

Read `/app/lines.txt` and write `/app/spacechars.txt` where each output line is the input line with a single space inserted between each pair of adjacent characters (the characters themselves unchanged, in order) (Python `' '.join(line)` with `line` one input line). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For example, `abc` becomes `a b c` and `hi!` becomes `h i !`.

Running `python3 /app/spacechars.py` should read `/app/lines.txt` and write `/app/spacechars.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
