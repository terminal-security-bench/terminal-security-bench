Implement `/app/md5-lines.py` that reads `/app/lines.txt` and writes `/app/hashes.txt` where each line is the lowercase hex MD5 of the corresponding input line's UTF-8 bytes (`hashlib.md5(line.encode()).hexdigest()`). Preserve line order, one per line, ending with a single trailing newline. Running `python3 /app/md5-lines.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
