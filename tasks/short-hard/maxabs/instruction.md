Implement `/app/maxabs.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/maxabs.txt` containing the MAXIMUM ABSOLUTE VALUE among the integers (0 if the file is empty) as a single line ending with a trailing newline. Running `python3 /app/maxabs.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
