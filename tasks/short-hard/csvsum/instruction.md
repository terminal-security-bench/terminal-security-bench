Implement `/app/csvsum.py` that sums a numeric column of a CSV file.

Read `/app/data.csv` (a CSV with a header row; it has an integer column named `amount`). Compute the sum of all
values in the `amount` column and write that single integer to `/app/total.txt` (just the number, no extra text).

Running `python3 /app/csvsum.py` should read `/app/data.csv` and write `/app/total.txt`.

Write the number alone, with no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
