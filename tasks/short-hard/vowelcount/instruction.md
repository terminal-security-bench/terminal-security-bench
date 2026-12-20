Implement `/app/vowelcount.py` that counts vowels in a file.

Read `/app/text.txt` and write `/app/vowels.txt` containing the total number of vowels (the letters a, e, i, o, u,
counted case-insensitively) as a single integer followed by a single trailing newline.

Running `python3 /app/vowelcount.py` should read `/app/text.txt` and write `/app/vowels.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
