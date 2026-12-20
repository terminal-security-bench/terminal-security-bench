Implement `/app/every3rd.py` that keeps every third character of each line.

Read `/app/lines.txt` and write `/app/every3rd.txt` where each output line is the characters at indices 0, 3, 6, ... of the input line (Python line[::3]) (Python `line[::3]` with `line` one input line). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For example, `abcdefg` becomes `adg` and `hello` becomes `hl`.

Running `python3 /app/every3rd.py` should read `/app/lines.txt` and write `/app/every3rd.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
