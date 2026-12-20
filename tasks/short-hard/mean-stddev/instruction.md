Implement `/app/mean-stddev.py` that reads `/app/nums.txt` (one float per line) and writes `/app/stats.txt` with two lines: the mean and the POPULATION standard deviation (`statistics.pstdev`), each rounded to 4 decimals and formatted `f'{v:.4f}'`, ending with a single trailing newline. Running `python3 /app/mean-stddev.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
