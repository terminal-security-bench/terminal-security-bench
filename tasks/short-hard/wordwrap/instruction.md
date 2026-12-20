Implement `/app/wordwrap.py` that greedy word-wraps a paragraph to a fixed width.

Read `/app/text.txt` (a single paragraph of whitespace-separated words). Produce `/app/wrapped.txt` by greedy
word-wrapping the words to a maximum line width of **40 characters**, using these exact rules:

- Split the input on any run of whitespace into words.
- Pack words greedily onto the current line separated by a single space; start a new line with a word only when
  adding it (a single space plus the word) would make the line length exceed 40 characters.
- A line may be exactly 40 characters. No trailing space on any line. Join lines with `\n` and end the file with a
  single trailing newline.

Running `python3 /app/wordwrap.py` should read `/app/text.txt` and write `/app/wrapped.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
