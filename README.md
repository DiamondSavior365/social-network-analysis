# Social Network Analysis

## Overview

This project implements serial and parallel Breadth-First
Search (BFS) algorithms to calculate closeness centrality
in social networks using Python and MPI.

## Datasets

| Dataset  |  Nodes |     Edges | Graph Type |
| -------- | -----: | --------: | ---------- |
| Facebook |  4,039 |    88,234 | Undirected |
| Twitter  | 81,306 | 1,768,149 | Directed   |

## Project Structure

- graph.py - Graph loading and preprocessing
- bfs.py - BFS and closeness centrality
- serial.py - Serial implementation
- parallel.py - Parallel MPI implementation
- datasets/ - Social network datasets
- results/ - Experimental results

## Local Environment Setup

Create a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

If MPI is not installed locally:

    python -m pip install mpich

## Download Datasets

    mkdir -p datasets results

    curl -L https://snap.stanford.edu/data/facebook_combined.txt.gz -o datasets/facebook_combined.txt.gz

    curl -L https://snap.stanford.edu/data/twitter_combined.txt.gz -o datasets/twitter_combined.txt.gz

## Serial Execution

    python serial.py facebook
    python serial.py twitter

## Parallel Execution

    mpiexec -n 4 python parallel.py facebook
    mpiexec -n 4 python parallel.py twitter

## Performance Analysis

- Execution time
- Speedup
- Efficiency
- Parallel cost
- Serial vs. parallel performance

## Output

The program generates output.txt containing the
closeness centrality of every node.

The terminal displays the top five nodes, average
centrality, and execution time.

Each execution overwrites output.txt.

## Notes

The final performance experiments will be conducted
on the HPC cluster.

The convention for unreachable nodes in the directed
Twitter graph is pending confirmation.
