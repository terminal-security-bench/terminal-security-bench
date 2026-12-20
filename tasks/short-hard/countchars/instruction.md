Implement `/app/countchars.py` that writes the character count of each line.

Read `/app/lines.txt` and write `/app/counts.txt` where each output line is the number of characters in the
corresponding input line (the line content without its trailing newline). Preserve line order, one count per line,
ending with a single trailing newline.

Running `python3 /app/countchars.py` should read `/app/lines.txt` and write `/app/counts.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
