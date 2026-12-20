Implement `/app/comment.py` that prefixes each line with a comment marker.

Read `/app/lines.txt` and write `/app/comment.txt` where each output line is `# ` (hash, space) followed by the
corresponding input line (Python `"# " + line`). Preserve line order, one line per input line, ending with a single
trailing newline.

Running `python3 /app/comment.py` should read `/app/lines.txt` and write `/app/comment.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
