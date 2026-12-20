Implement `/app/wordfreq.py` that computes word frequencies from a text corpus.

Read `/app/corpus.txt` (plain UTF-8 text, words separated by whitespace, one or more lines). Count how many
times each distinct word appears (split on whitespace; treat words case-sensitively, exactly as they appear).
Write the result to `/app/freq.json` as a single JSON object mapping each word to its integer count.

Running `python3 /app/wordfreq.py` should read `/app/corpus.txt` and write `/app/freq.json`.

Write the object exactly as `json.dump(counts, f)` writes it: Python's default separators, words in the order they first appear, no indentation and no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
