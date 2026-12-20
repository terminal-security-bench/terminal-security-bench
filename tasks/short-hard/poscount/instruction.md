Implement `/app/poscount.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/poscount.txt` containing the COUNT of the POSITIVE integers (greater than zero; 0 if there are none) as a single line ending with a trailing newline. Running `python3 /app/poscount.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
