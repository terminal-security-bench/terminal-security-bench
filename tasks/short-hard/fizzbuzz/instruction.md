Implement `/app/fizzbuzz.py` that writes the classic FizzBuzz sequence.

Read an integer N from `/app/n.txt`. Write `/app/fizzbuzz.txt` with one line for each i from 1 to N inclusive:
`Fizz` if i is divisible by 3, `Buzz` if divisible by 5, `FizzBuzz` if divisible by both, otherwise the number i
itself. One value per line, ending with a single trailing newline.

Running `python3 /app/fizzbuzz.py` should read `/app/n.txt` and write `/app/fizzbuzz.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
