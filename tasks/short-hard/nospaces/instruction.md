Implement `/app/nospaces.py` that removes spaces from each line.

Read `/app/lines.txt` and write `/app/nospaces.txt` where each output line is the corresponding input line with every
ASCII space character (U+0020) removed (other characters, including tabs, unchanged). Preserve line order, one line
per input line, ending with a single trailing newline.

Running `python3 /app/nospaces.py` should read `/app/lines.txt` and write `/app/nospaces.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
