Implement `/app/trimline.py` that strips surrounding whitespace from each line.

Read `/app/lines.txt` and write `/app/trimmed.txt` where each output line is the corresponding input line with leading
and trailing whitespace removed (Python `str.strip()`). Preserve line order, one line per input line, ending with a
single trailing newline.

Running `python3 /app/trimline.py` should read `/app/lines.txt` and write `/app/trimmed.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
