Implement `/app/histbin.py` that reads `/app/nums.txt` (one integer 0-99 per line) and writes `/app/hist.txt` with two lines: the count of values strictly less than 50, then the count of values greater than or equal to 50 -- each an integer on its own line, ending with a trailing newline. Running `python3 /app/histbin.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
