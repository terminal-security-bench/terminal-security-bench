Implement `/app/reversestr.py` that reverses the characters of each line.

Read `/app/lines.txt` and write `/app/reversed.txt` where each line's characters are reversed (the line order is
preserved; only the characters within each line are reversed). One line per output line, ending with a single
trailing newline.

Running `python3 /app/reversestr.py` should read `/app/lines.txt` and write `/app/reversed.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
