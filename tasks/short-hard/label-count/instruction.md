Implement `/app/labelcount.py` that tallies labels in a JSON Lines dataset.

Read `/app/dataset.jsonl` (one JSON object per line, each with a string `label` field). Count how many rows have
each distinct label and write the result to `/app/counts.json` as a JSON object mapping label -> integer count.

Running `python3 /app/labelcount.py` should read `/app/dataset.jsonl` and write `/app/counts.json`.

Write the object exactly as `json.dump(counts, f)` writes it: Python's default separators, labels in the order they first appear, no indentation and no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
