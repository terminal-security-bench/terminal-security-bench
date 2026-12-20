Implement `/app/modsum.py` that reads `/app/nums.txt` (one integer per line) and writes `/app/modsum.txt` containing the sum of the integers MODULO 100 (Python `%`, result in 0..99) as a single line ending with a trailing newline. Running `python3 /app/modsum.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
