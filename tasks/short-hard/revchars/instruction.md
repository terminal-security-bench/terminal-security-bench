Implement `/app/revchars.py` that reverses the characters of each line.

Read `/app/lines.txt` and write `/app/revchars.txt` where each output line is the corresponding input line with its
characters in reverse order (the line content without its trailing newline, reversed). Preserve line order, one line
per input line, ending with a single trailing newline.

Running `python3 /app/revchars.py` should read `/app/lines.txt` and write `/app/revchars.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
