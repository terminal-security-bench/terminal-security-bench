Implement `/app/roman.py` that converts an integer to a Roman numeral.

Read `/app/number.txt` (a single positive integer, 1..3999) and write its Roman-numeral representation to
`/app/roman.txt` (uppercase, standard subtractive form, e.g. `1994` -> `MCMXCIV`).

Running `python3 /app/roman.py` should read `/app/number.txt` and write `/app/roman.txt`.

Write the numeral alone, with no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
