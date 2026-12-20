Implement `/app/countspaces.py` that counts the space characters on each line.

Read `/app/lines.txt` and write `/app/countspaces.txt` where each output line is the number of space characters (`' '`)
on the corresponding input line (Python `str(line.count(" "))`). Split the input with `str.splitlines()`. Preserve line
order, one output line per input line, ending with a single trailing newline. For example, `a b c` becomes `2`, `hello`
becomes `0`, and `x  y` becomes `2`.

Running `python3 /app/countspaces.py` should read `/app/lines.txt` and write `/app/countspaces.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
