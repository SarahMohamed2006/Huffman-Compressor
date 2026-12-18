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

## Algorithm 2: Huffman Tree Construction

1. Create a leaf node for each character using its frequency.
2. Sort the nodes by frequency in ascending order.
3. Repeatedly remove the two nodes with the smallest frequencies.
4. Create a parent node with their combined frequency.
5. Insert the parent back into the sorted list.
6. Continue until one node remains. This node is the root of the Huffman Tree.

Each merge combines the two smallest frequencies. The resulting tree is used by Algorithm 3 to generate the binary codes.

### Test 1 result

Input frequencies: A 3, B 5, C 6, D 9, E 15.

| Round | First Node | Second Node | Combined Frequency |
|:-:|:-:|:-:|:-:|
| 1 | A (3) | B (5) | 8 |
| 2 | C (6) | AB (8) | 14 |
| 3 | D (9) | CAB (14) | 23 |
| 4 | E (15) | DCAB (23) | 38 |

**Root frequency:** 38

### Test 2 result

Input message: `ABRACADABRA`

Sorted frequencies: C (1), D (1), B (2), R (2), A (5).

| Round | First Node | Second Node | Combined Frequency |
|:-:|:-:|:-:|:-:|
| 1 | C (1) | D (1) | 2 |
| 2 | B (2) | CD (2) | 4 |
| 3 | R (2) | BCD (4) | 6 |
| 4 | A (5) | RBCD (6) | 11 |

**Root frequency:** 11 (equal to the message length).

### Cost

Let d be the number of distinct characters.

| Operation | Count | Cost |
|-----------|:-:|------|
| Initial sorting | 1 | O(d log d) |
| Merging nodes | d - 1 | d - 1 frequency additions |
| Reinserting merged nodes | Up to O(d) per merge | O(d²) total |
| Total tree nodes | 2d - 1 | O(d) space |

**Overall Time Complexity:** O(d²), because the implementation uses a sorted list and reinserts each merged node while maintaining the order.

**Space Complexity:** O(d).

**Test 1 statistics:** 4 merges, 4 frequency additions, 6 reinsertion comparisons.

**Test 2 statistics:** 4 merges, 4 frequency additions, 6 reinsertion comparisons.

*Note: Reinsertion comparisons count only the comparisons performed while inserting merged nodes back into the sorted list. Initial sorting comparisons are not included.*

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
