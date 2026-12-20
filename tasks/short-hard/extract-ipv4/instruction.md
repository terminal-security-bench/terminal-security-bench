Implement `/app/extract-ipv4.py` that reads `/app/log.txt` and writes `/app/ips.txt` with every IPv4 address that appears (regex `\b(?:\d{1,3}\.){3}\d{1,3}\b`), in order of appearance, NOT de-duplicated, one per line, ending with a single trailing newline. Running `python3 /app/extract-ipv4.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
