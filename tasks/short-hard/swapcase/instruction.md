Implement `/app/swapcase.py` that swaps the case of every letter.

Read `/app/text.txt` and write `/app/swapped.txt` where every uppercase letter becomes lowercase and every lowercase
letter becomes uppercase (non-letters unchanged, line structure preserved), ending with a single trailing newline.

Running `python3 /app/swapcase.py` should read `/app/text.txt` and write `/app/swapped.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
