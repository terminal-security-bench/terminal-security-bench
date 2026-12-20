Implement `/app/lastword.py` that writes the last word of each line.

Read `/app/lines.txt` and write `/app/last.txt` where each output line is the last whitespace-separated word of the
corresponding input line (a line with no words yields an empty output line). Preserve line order, one word per line,
ending with a single trailing newline.

Running `python3 /app/lastword.py` should read `/app/lines.txt` and write `/app/last.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
