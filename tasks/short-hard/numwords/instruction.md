Implement `/app/numwords.py` that outputs the word count of each line.

Read `/app/lines.txt` and write `/app/numwords.txt` where each output line is the number of whitespace-separated words
in the corresponding input line (Python `len(line.split())`). Preserve line order, one count per line, ending with a
single trailing newline.

Running `python3 /app/numwords.py` should read `/app/lines.txt` and write `/app/numwords.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
