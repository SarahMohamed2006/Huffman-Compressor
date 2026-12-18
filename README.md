# Huffman Compressor

Algorithm Design team project (project 3): compress a text message with Huffman coding.
Count the letters, build the tree, encode, decode and compare the sizes.

## Algorithms

| # | Algorithm | File |
|:-:|-----------|------|
| 1 | Letter counting and sorting | `src/counting.py` |
| 2 | Huffman tree | `src/huffman_tree.py` |
| 3 | Codes and encoder | `src/encoder.py` |
| 4 | Decoder | `src/decoder.py` |
| 5 | Cost report | `src/cost_report.py` |

## Test inputs

| Test | Input |
|------|-------|
| Test 1 (letter counts) | A 3, B 5, C 6, D 9, E 15 |
| Test 2 (message) | `ABRACADABRA` |

## Algorithm 1: letter counting and sorting

1. Count the letters with a count array of size 128 (the counting-sort idea).
2. Sort the letters by count, ascending, with insertion sort.

**Test 2 result** (8 comparisons):

| Letter | C | D | B | R | A |
|--------|:-:|:-:|:-:|:-:|:-:|
| Count  | 1 | 1 | 2 | 2 | 5 |

**Cost**

| Step | Cost |
|------|------|
| Counting | Θ(n + k), n = message length, k = 128 |
| Insertion sort, best case | Θ(d), d = number of different letters |
| Insertion sort, worst case | Θ(d²) |

## Algorithm 3: codes and encoder

1. Walk the tree for the codes (left = 0, right = 1).
2. Turn the message into bits, one code per letter.

**Test 1 result** (counts A 3, B 5, C 6, D 9, E 15), total = 83 bits:

| Letter | A | B | C | D | E |
|--------|:-:|:-:|:-:|:-:|:-:|
| Code   | 1110 | 1111 | 110 | 10 | 0 |

**Test 2 result** (`ABRACADABRA`), total = 23 bits:

| Letter | A | R | B | C | D |
|--------|:-:|:-:|:-:|:-:|:-:|
| Code   | 0 | 10 | 110 | 1110 | 1111 |

Bits: `01101001110011110110100`

**Cost**

| Step | Counted | Cost |
|------|---------|------|
| Walk the tree | 9 nodes visited (d = 5) | Θ(d) |
| Encode the message | 11 letters (n = 11) | Θ(n) |