Implement `/app/rotate1.py` that rotates each line one character to the left.

Read `/app/lines.txt` and write `/app/rotate1.txt` where each output line is the input line rotated left by one
character: the first character moves to the end (Python: `line[1:] + line[0]` for non-empty lines; empty lines stay
empty). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a
single trailing newline. For example, `hello` becomes `elloh` and `abc` becomes `bca`.

Running `python3 /app/rotate1.py` should read `/app/lines.txt` and write `/app/rotate1.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
