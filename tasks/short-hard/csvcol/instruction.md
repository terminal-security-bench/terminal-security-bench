Implement `/app/csvcol.py` that extracts one column from a CSV file.

Read `/app/data.csv` (comma-separated, with a header row). Write `/app/col.txt` containing the values of the `score`
column, one per line, for the data rows only (exclude the header), ending with a single trailing newline.

Running `python3 /app/csvcol.py` should read `/app/data.csv` and write `/app/col.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
