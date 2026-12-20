Implement `/app/numbered.py` that prefixes each line with its line number.

Read `/app/lines.txt` and write `/app/numbered.txt` where each output line is the 1-based line number, a colon, a
single space, and then the corresponding input line (e.g. the first line becomes `1: <first line>`). Preserve line
order, one line per input line, ending with a single trailing newline.

Running `python3 /app/numbered.py` should read `/app/lines.txt` and write `/app/numbered.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
