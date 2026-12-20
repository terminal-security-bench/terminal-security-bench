Implement `/app/slugify.py` that turns text into a URL slug.

Provide a function `slugify(text)` that: lowercases the text, replaces every run of non-alphanumeric characters
with a single hyphen `-`, and strips leading/trailing hyphens. For example `slugify("Hello, World!")` returns
`"hello-world"`.

Also make `/app/slugify.py` runnable as a script: `python3 /app/slugify.py` should read `/app/input.txt`, slugify
its (stripped) contents, and write the resulting slug to `/app/slug.txt`.

Write the slug alone, with no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
