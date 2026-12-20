Implement `/app/fibonacci.py` that reads integer N from `/app/n.txt` and writes `/app/fib.txt` with the first N Fibonacci numbers starting 0, 1, 1, 2, 3, ... one per line, ending with a single trailing newline.

Running `python3 /app/fibonacci.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
