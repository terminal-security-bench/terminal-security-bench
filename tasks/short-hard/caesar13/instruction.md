Implement `/app/caesar13.py` that applies ROT13 to each line (Caesar shift by 13). Read `/app/lines.txt` and write `/app/caesar13.txt` where each output line is the input line with every ASCII letter shifted forward by thirteen (a->n, A->N), non-letters unchanged. Split with `str.splitlines()`, one output line per input line, ending with a single trailing newline. Running `python3 /app/caesar13.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
