Implement `/app/sumcol.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/sum.txt` containing their sum as a single line ending with a trailing newline. Running `python3 /app/sumcol.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
