Implement `/app/prodall.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/prod.txt` containing the product of all of them as a single line ending with a trailing newline. Running `python3 /app/prodall.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
