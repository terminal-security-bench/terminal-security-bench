Implement `/app/colmax.py` that reads `/app/matrix.txt` (each line is space-separated integers, all rows the same length) and writes `/app/maxes.txt` a single line of the per-column maxima, space-separated, ending with a trailing newline. Running `python3 /app/colmax.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
