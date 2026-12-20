Implement `/app/devowel.py` that removes vowels from each line.

Read `/app/lines.txt` and write `/app/devowel.txt` where each output line is the corresponding input line with every
ASCII vowel removed (the characters a, e, i, o, u in both lower and upper case; all other characters unchanged).
Preserve line order, one line per input line, ending with a single trailing newline.

Running `python3 /app/devowel.py` should read `/app/lines.txt` and write `/app/devowel.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
