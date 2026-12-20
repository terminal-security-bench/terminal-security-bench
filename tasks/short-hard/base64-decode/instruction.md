Implement `/app/base64-decode.py` that reads `/app/encoded.txt` (one standard Base64 string per line) and writes `/app/decoded.txt` where each line is the UTF-8 decoding of the corresponding input line. Preserve line order, one output line per input line, ending with a single trailing newline. Running `python3 /app/base64-decode.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
