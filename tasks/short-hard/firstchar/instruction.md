Implement `/app/firstchar.py` that outputs the first character of each line.

Read `/app/lines.txt` and write `/app/firstchar.txt` where each output line is the first character of the
corresponding input line (a line with no characters yields an empty output line; Python `line[:1]`). Preserve line
order, one line per input line, ending with a single trailing newline.

Running `python3 /app/firstchar.py` should read `/app/lines.txt` and write `/app/firstchar.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
