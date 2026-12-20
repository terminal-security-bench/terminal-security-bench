Implement `/app/median.py` that computes the median of a list of integers.

Read `/app/nums.txt` (one integer per line; an odd number of values). Write `/app/median.txt` containing the median
(the middle value after sorting) as a single integer followed by a single trailing newline.

Running `python3 /app/median.py` should read `/app/nums.txt` and write `/app/median.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
