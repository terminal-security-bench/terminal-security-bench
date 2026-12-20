Implement `/app/top-words.py` that reads `/app/corpus.txt`, splits on whitespace (`text.split()`), and writes `/app/top.txt` with the 3 most frequent words as `word count` per line (count descending, ties broken by the word ascending), ending with a single trailing newline. Running `python3 /app/top-words.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
