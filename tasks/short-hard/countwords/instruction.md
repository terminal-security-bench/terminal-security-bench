Implement `/app/countwords.py` that counts the total number of words in a file.

Read `/app/doc.txt` and write `/app/count.txt` containing the total word count (split on any whitespace) as a single
integer followed by a single trailing newline.

Running `python3 /app/countwords.py` should read `/app/doc.txt` and write `/app/count.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
