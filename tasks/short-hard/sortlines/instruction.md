Implement `/app/sortlines.py` that sorts the lines of the input.

Read `/app/lines.txt` and write `/app/sorted.txt` with the input lines sorted in ascending lexicographic (Unicode
code point) order -- Python's default `sorted(lines)` over the lines with their trailing newlines stripped. Write one
line per input line, ending with a single trailing newline.

Running `python3 /app/sortlines.py` should read `/app/lines.txt` and write `/app/sorted.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
