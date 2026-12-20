Implement `/app/avgint.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/avg.txt` containing the floor of their average (integer division of the sum by the count) as a single line ending with a trailing newline. Running `python3 /app/avgint.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
