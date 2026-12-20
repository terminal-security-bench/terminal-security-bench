Implement `/app/keepalnum.py` that keeps only the alphanumeric characters of each line.

Read `/app/lines.txt` and write `/app/keepalnum.txt` where each output line is the input line with only its alphanumeric characters (letters and digits) kept, in order, and every other character removed (Python `''.join(c for c in line if c.isalnum())` with `line` one input line). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For example, `a1-b2!` becomes `a1b2` and `hi there` becomes `hithere`.

Running `python3 /app/keepalnum.py` should read `/app/lines.txt` and write `/app/keepalnum.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
