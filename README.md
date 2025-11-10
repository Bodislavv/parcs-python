# PARCS MD5 Brute-force (Python)

This project showcases sequential and parallel implementations of an MD5 password brute-force search. The parallel version targets a distributed setup using PARCS/Pyro4 where workers search disjoint index ranges.

## Project structure

- `solution_sequential.py` — sequential implementation (`Solver.mymap`).
- `solution.py` — parallel implementation (range partitioning + `search_chunk` + `myreduce`).
- `input.txt` — input file in the following format:
  1. Target MD5 hash (string)
  2. Password length (integer)
  3. Charset (string of symbols, e.g., `abcdefghijklmnopqrstuvwxyz0123456789`)

Example `input.txt`:

```
8c1498b0c253799ab924e661992a9a0d
6
abcdefghijklmnopqrstuvwxyz0123456789
```

## Run (sequential)

```python
from solution_sequential import Solver

solver = Solver(input_file_name='input.txt', output_file_name='output.txt')
solver.solve()
print('Result written to output.txt')
```

## Run (parallel, with workers)

The exact setup depends on your PARCS/Pyro4 integration (how you create and register workers). A simplified outline:

```python
from solution import Solver

# Example: `workers` are Pyro4 worker proxies that expose `search_chunk`
workers = [worker1, worker2, worker3]  # creation depends on your infrastructure

solver = Solver(workers=workers, input_file_name='input.txt', output_file_name='output.txt')
solver.solve()
print('Result written to output.txt')
```

## Notes

- The sequential version is fully self-contained for local testing.
- The parallel version expects available workers (Pyro4) that receive an index subrange and return the found password or `None`.


