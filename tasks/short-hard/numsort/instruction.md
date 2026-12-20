Implement `/app/numsort.py` that sorts a list of integers.

Read `/app/nums.txt` (one integer per line). Write `/app/sorted.txt` with the same integers in numeric ascending
order, one per line, ending with a single trailing newline.

Running `python3 /app/numsort.py` should read `/app/nums.txt` and write `/app/sorted.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
