Implement `/app/csv-select-col.py` that reads `/app/data.csv` (a header row then data rows, comma-separated, no embedded commas) and writes `/app/names.txt` with the value of the `name` column for each data row, in order, one per line, ending with a single trailing newline. Use `csv.DictReader`. Running `python3 /app/csv-select-col.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
