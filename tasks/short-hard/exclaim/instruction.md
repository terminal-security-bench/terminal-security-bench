Implement `/app/exclaim.py` that appends an exclamation mark to each line.

Read `/app/lines.txt` and write `/app/exclaim.txt` where each output line is the corresponding input line with a
single `!` character appended (Python `line + "!"`). Preserve line order, one line per input line, ending with a
single trailing newline.

Running `python3 /app/exclaim.py` should read `/app/lines.txt` and write `/app/exclaim.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
