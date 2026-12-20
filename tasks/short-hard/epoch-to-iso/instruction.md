Implement `/app/epoch-to-iso.py` that reads `/app/epochs.txt` (one integer unix timestamp in seconds per line) and writes `/app/iso.txt` with each converted to UTC in `YYYY-MM-DDTHH:MM:SS` form (`datetime.datetime.utcfromtimestamp(n).strftime('%Y-%m-%dT%H:%M:%S')`), one per line, ending with a single trailing newline. Running `python3 /app/epoch-to-iso.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
