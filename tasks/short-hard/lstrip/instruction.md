Implement `/app/lstrip.py` that strips leading whitespace from each line.

Read `/app/lines.txt` and write `/app/lstripped.txt` where each output line is the corresponding input line with
leading whitespace removed (Python `line.lstrip()`; trailing whitespace and interior content unchanged). Preserve line
order, one line per input line, ending with a single trailing newline.

Running `python3 /app/lstrip.py` should read `/app/lines.txt` and write `/app/lstripped.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
