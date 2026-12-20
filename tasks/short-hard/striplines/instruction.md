Implement `/app/striplines.py` that strips whitespace from each line.

Read `/app/lines.txt` and write `/app/stripped.txt` where each line has its leading and trailing whitespace removed
(the line order is preserved). One line per output line, ending with a single trailing newline.

Running `python3 /app/striplines.py` should read `/app/lines.txt` and write `/app/stripped.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
