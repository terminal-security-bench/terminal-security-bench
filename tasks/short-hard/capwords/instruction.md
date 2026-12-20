Implement `/app/capwords.py` that capitalizes the words on each line.

Read `/app/lines.txt` and write `/app/capwords.txt` where each output line is `string.capwords(line)` of the
corresponding input line (split on whitespace, capitalize each word, join with single spaces). Preserve line order,
one output line per input line, ending with a single trailing newline.

Running `python3 /app/capwords.py` should read `/app/lines.txt` and write `/app/capwords.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
