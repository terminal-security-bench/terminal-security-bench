Implement `/app/sumeven.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/sumeven.txt` containing the SUM of the EVEN integers (0 if there are none) as a single line ending with a trailing newline. Running `python3 /app/sumeven.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
