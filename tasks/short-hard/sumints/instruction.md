Implement `/app/sumints.py` that sums a list of integers.

Read `/app/nums.txt` (one integer per line) and write `/app/sum.txt` containing their total as a single integer
followed by a single trailing newline.

Running `python3 /app/sumints.py` should read `/app/nums.txt` and write `/app/sum.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
