Implement `/app/togglecase.py` that swaps the case of every letter on each line.

Read `/app/lines.txt` and write `/app/togglecase.txt` where each output line is the input line with every letter's case swapped (upper<->lower), non-letters unchanged (Python `line.swapcase()` with `line` one input line). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For example, `Hello World` becomes `hELLO wORLD`.

Running `python3 /app/togglecase.py` should read `/app/lines.txt` and write `/app/togglecase.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
