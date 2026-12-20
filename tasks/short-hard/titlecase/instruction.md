Implement `/app/titlecase.py` that title-cases each line.

Read `/app/lines.txt` and write `/app/title.txt` where each output line is the corresponding input line title-cased
(Python `str.title()` semantics: the first letter of each word uppercased and the rest lowercased). Preserve line
order, one line per input line, ending with a single trailing newline.

Running `python3 /app/titlecase.py` should read `/app/lines.txt` and write `/app/title.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
