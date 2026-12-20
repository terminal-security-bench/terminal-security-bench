Implement `/app/mirror.py` that mirrors each line.

Read `/app/lines.txt` and write `/app/mirror.txt` where each output line is the corresponding input line followed by
its reverse (Python `line + line[::-1]`). Preserve line order, one line per input line, ending with a single trailing
newline.

Running `python3 /app/mirror.py` should read `/app/lines.txt` and write `/app/mirror.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
