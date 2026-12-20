Implement `/app/maxnum.py` that finds the maximum integer in a file.

Read `/app/nums.txt` (one integer per line) and write `/app/max.txt` containing the largest value as a single
integer followed by a single trailing newline.

Running `python3 /app/maxnum.py` should read `/app/nums.txt` and write `/app/max.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
