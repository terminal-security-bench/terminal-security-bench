Implement `/app/linelen.py` that prefixes each line with its length.

Read `/app/lines.txt` and write `/app/linelen.txt` where each output line is the number of characters in the input
line **not counting the line break**, a single space, then the line itself. Split the input with Python's
`str.splitlines()` (so each `line` has no trailing newline), and write `f"{len(line)} {line}"` per line. Preserve line
order, one output line per input line, ending with a single trailing newline. For example, the input line `hello`
becomes `5 hello`.

Running `python3 /app/linelen.py` should read `/app/lines.txt` and write `/app/linelen.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
