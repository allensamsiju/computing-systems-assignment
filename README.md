# Computing Systems Investigator: Mission 3, Option 1

**Question:** Does workload size affect execution time?

`workload_benchmark.py` times two tasks at three input sizes (100,000, 1,000,000 and 5,000,000 items):

- `loop_sum`: a plain Python loop that adds up n numbers
- `sort`: `sorted()` on a list of n random floats (fixed seed 42, so the data is the same every run)

Each task is repeated 5 times per size. The program prints the minimum, median and maximum time and saves every run to `results.csv`.

## Where it ran
Locally, on my own laptop (Windows 11, Python 3.14.7). All timings describe that device.

## How to run
1. Install Python 3 from python.org.
2. Download `workload_benchmark.py`.
3. Close other applications and plug the laptop in.
4. In Command Prompt, in the same folder, run: `python workload_benchmark.py`
5. Read the printed table and open `results.csv`. Run it twice to see the variation.

## Files
- `workload_benchmark.py`: the program
- `results.csv`: my own output from running it (add this file from your folder)
- `README.md`: this file
