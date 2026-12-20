Implement `/app/revlines.py` that reverses the order of lines in a file.

Read `/app/lines.txt` and write `/app/reversed.txt` containing the same lines in reverse order (the last input line
first, the first input line last), one per line, ending with a single trailing newline.

Running `python3 /app/revlines.py` should read `/app/lines.txt` and write `/app/reversed.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
