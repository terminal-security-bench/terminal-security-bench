Implement `/app/maxline.py` that finds the longest line in a file.

Read `/app/lines.txt` and write `/app/longest.txt` containing the single longest line (by character count). If two
lines tie for longest, keep the one that appears first. Write that line followed by a single trailing newline.

Running `python3 /app/maxline.py` should read `/app/lines.txt` and write `/app/longest.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
