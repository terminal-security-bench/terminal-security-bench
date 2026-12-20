Implement `/app/downcase.py` that lowercases each line.

Read `/app/lines.txt` and write `/app/lower.txt` where each output line is the corresponding input line with every
letter lowercased (ASCII and Unicode via `str.lower()`). Preserve line order, one line per input line, ending with a
single trailing newline.

Running `python3 /app/downcase.py` should read `/app/lines.txt` and write `/app/lower.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
