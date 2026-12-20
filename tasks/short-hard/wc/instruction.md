Implement `/app/wc.py` that reads `/app/text.txt` and writes `/app/wc.txt` with a single line `<lines> <words> <chars>`: `len(text.splitlines())`, `len(text.split())`, `len(text)`, ending with a newline.

Running `python3 /app/wc.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
