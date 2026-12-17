# Huffman Compressor

Algorithm Design team project (project 3): compress a text message with Huffman coding.
Count the letters, build the tree, encode, decode and compare the sizes.

```

## Test inputs

- Test 1 (letter counts): A 3, B 5, C 6, D 9, E 15
- Test 2 (message): `ABRACADABRA`

## Algorithm 1: letter counting and sorting

1. Count the letters with a count array of size 128 (the counting-sort idea).
2. Sort the letters by count, ascending, with insertion sort.

Test 2 result: `C 1, D 1, B 2, R 2, A 5` (8 comparisons)

| Step | Cost |
|------|------|
| Counting | Θ(n + k), n = message length, k = 128 |
| Insertion sort, best case | Θ(d), d = number of different letters |
| Insertion sort, worst case | Θ(d²) |
