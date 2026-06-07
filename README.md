# CLRS Notebook

Self-teach every major algorithm in *Introduction to Algorithms* (Cormen,
Leiserson, Rivest, Stein) **LeetCode-style**: read a short problem statement,
implement a stub until the tests pass, then compare against a hidden reference.

## How it works

Each algorithm lives in its own folder, e.g.
`part1_foundations/01_insertion_sort/`, containing:

| File | Purpose |
| --- | --- |
| `README.md` | The problem: what to implement, signature, constraints, complexity target. |
| `<algorithm>.py` | **The stub you edit.** Functions raise `NotImplementedError`. |
| `test_<algorithm>.py` | `pytest` tests. Run them until they pass. |
| `solution_reference.py` | Hidden reference solution. Peek only after you try. |

The tests import the code through a small loader (`clrs_test_utils.py`) so the
exact same tests can run against *your* stub (default) or the reference
solution. That is how the repo guarantees every reference is correct.

## Setup

```bash
cd clrs-notebook
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Workflow

```bash
# See what to do next
./study.py next

# Read the problem
open part1_foundations/01_insertion_sort/README.md

# Edit the stub:  part1_foundations/01_insertion_sort/insertion_sort.py

# Run just that algorithm's tests
./study.py test insertion_sort

# Stuck? Run the reference against the same tests to confirm they're solvable
./study.py check insertion_sort

# Reveal the reference solution
./study.py reveal insertion_sort

# Track overall progress
./study.py progress
```

You can also use raw `pytest`:

```bash
pytest part1_foundations/01_insertion_sort        # your code
CLRS_TARGET=reference pytest                       # every reference solution
pytest                                             # the whole notebook
```

## Curriculum

Algorithms are ordered the way CLRS teaches them. See `PROGRESS.md` for the
full checklist.

1. **Part I – Foundations:** insertion sort, merge sort, maximum subarray, Strassen.
2. **Part II – Sorting & order statistics:** heapsort, quicksort, counting/radix/bucket sort, randomized select, median-of-medians.
3. **Part III – Data structures:** stack/queue, linked list, hash table, BST, red-black tree, order-statistic tree.
4. **Part IV – Advanced design:** rod cutting, matrix-chain, LCS, optimal BST, activity selection, Huffman.
5. **Part V – Advanced data structures:** B-tree, Fibonacci heap, van Emde Boas tree, union-find.
6. **Part VI – Graphs:** BFS, DFS, topological sort, SCC, Kruskal, Prim, Bellman-Ford, DAG shortest paths, Dijkstra, Floyd-Warshall, Johnson, Ford-Fulkerson, bipartite matching.
7. **Part VII – Selected topics:** LU decomposition, simplex, FFT, number theory (gcd, modexp, Miller-Rabin, RSA), string matching (naive, Rabin-Karp, KMP, automaton), geometry (convex hull, closest pair, segment intersection), approximation (vertex cover, TSP, set cover, subset-sum).

## Rules of the game

- Implement only inside the `<algorithm>.py` stub files.
- Don't import `solution_reference` from your code.
- Try to hit the complexity target stated in each `README.md`, not just pass the tests.
