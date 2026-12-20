Implement `/app/lastupper.py` that upper-cases the last character of each line.

Read `/app/lines.txt` and write `/app/lastupper.txt` where each output line is the input line with only its last
character upper-cased and the rest unchanged (Python `line[:-1] + line[-1:].upper()`). Split the input with
`str.splitlines()`. Preserve line order, one output line per input line, ending with a single trailing newline. For
example, `hello` becomes `hellO` and a blank line stays empty.

Running `python3 /app/lastupper.py` should read `/app/lines.txt` and write `/app/lastupper.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
