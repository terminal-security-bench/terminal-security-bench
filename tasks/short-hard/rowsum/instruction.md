Implement `/app/rowsum.py` that reads `/app/grid.txt` (each non-empty line is whitespace-separated integers) and writes `/app/rowsum.txt` with the sum of each row, one integer per line in input order, ending with a trailing newline. Running `python3 /app/rowsum.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
