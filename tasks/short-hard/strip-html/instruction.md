Implement `/app/strip-html.py` that reads `/app/page.html` and writes `/app/text.txt` with every HTML tag removed. A tag is any run of characters from a `<` up to and including the next `>`; delete every such run and keep ALL other characters exactly as they are, including the spaces and newlines between tags. The input already ends with a newline; do not add another. Running `python3 /app/strip-html.py` reads the input and writes the output. For example `<p>Hello</p> <b>world</b>` becomes `Hello world`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
