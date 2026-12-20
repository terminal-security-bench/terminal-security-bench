Implement `/app/rle-encode.py` that reads `/app/lines.txt` and writes `/app/rle.txt` where each output line is the run-length encoding of the input line: each maximal run of a repeated character becomes that character followed by the decimal run length (`aaab`->`a3b1`, `xxxx`->`x4`). Preserve line order, one output line per input line, ending with a single trailing newline. Running `python3 /app/rle-encode.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
