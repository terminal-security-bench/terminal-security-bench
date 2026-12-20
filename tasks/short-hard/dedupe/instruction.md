Implement `/app/dedupe.py` that collapses adjacent duplicate lines.

Read `/app/lines.txt` and write `/app/dedupe.txt` where any run of consecutive identical lines is collapsed to a
single line (like `uniq`). Non-adjacent duplicates are kept. Preserve the order of the surviving lines, one per output
line, ending with a single trailing newline.

Running `python3 /app/dedupe.py` should read `/app/lines.txt` and write `/app/dedupe.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
