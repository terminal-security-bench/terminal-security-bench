Implement `/app/caesar21.py` that Caesar-shifts each letter of each line forward by 21.

Read `/app/lines.txt` and write `/app/caesar21.txt` where each output line is the input line with every ASCII letter shifted forward by twenty-one in the alphabet (a->v, f->a, A->V), non-letters unchanged (Python `''.join((chr((ord(c)-97+21)%26+97) if 'a'<=c<='z' else chr((ord(c)-65+21)%26+65) if 'A'<=c<='Z' else c) for c in line)` with `line` one input line). Split the input with `str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For example, `abc` becomes `vwx` and `Hello!` becomes `Czggj!`.

Running `python3 /app/caesar21.py` should read `/app/lines.txt` and write `/app/caesar21.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
