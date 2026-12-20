Implement `/app/wordlen.py` that reads `/app/words.txt` (one word per line) and writes `/app/lengths.txt` where each line is the integer character length of the corresponding input word. Preserve order, one line per input line, ending with a single trailing newline. Running `python3 /app/wordlen.py` should read the input and write the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
