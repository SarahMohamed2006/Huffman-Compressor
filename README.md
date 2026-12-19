# Huffman Compressor

**Algorithm Design — Project 3**

A menu-driven Huffman text compressor. The program counts character frequencies, builds a Huffman tree, generates binary codes, encodes and decodes text, and compares the storage cost of ASCII, fixed-size coding, and Huffman coding (including the code table).

## Team

| # | Algorithm | Owner | Student ID |
|:-:|-----------|-------|:-:|
| 1 | Letter counting and sorting | Salma Maher Ali Barakat | 2401245262 |
| 2 | Huffman tree | Sara Mohamed Ibrahim Abdel Qawy | 2401247560 |
| 3 | Codes and encoder | Renad Adel Abdel Fattah Mohamed | 2401247764 |
| 4 | Decoder | Roqaia Hossam Soliman Hassan Mansour | 2401246201 |
| 5 | Cost report | Shahd Ahmed Farghaly Ahmed | 2401248124 |

## Run the project

From the project root:

```bash
python main.py
```

No third-party packages are required (Python 3).

To run the project's checks:

```bash
python tests/test_project.py
```

## Project structure

```text
Huffman-Compressor/
│
├── main.py                 # Main runner: menus, workflow, and calls to algorithms
│
├── src/
│   ├── counting.py         # Algorithm 1: count characters and insertion sort
│   ├── huffman_tree.py     # Algorithm 2: build the Huffman tree
│   ├── node.py             # Tree node data structure
│   ├── encoder.py          # Algorithm 3: generate codes and encode text
│   ├── decoder.py          # Algorithm 4: decode the bit string
│   └── cost_report.py      # Algorithm 5: compare storage costs
│
├── tests/
│   └── test_project.py     # Test cases and expected results
│
├── outputs/
│   └── test_output.txt     # Saved output from the complete demo
│
├── report/
│   └── report.md           # Project report and analysis
│
├── .gitignore
└── README.md
```

## Separation of responsibilities

- `main.py` is the single entry point. It handles the menus, prepares the input, imports the algorithm functions from `src/`, calls them in order, and displays/saves the results. It coordinates the algorithms but does not implement their core logic.
- Each algorithm is implemented in its own module under `src/`. These modules can be opened and explained independently.
- `tests/` contains checks; it is not part of the normal application run.
- `outputs/` stores generated program output. The complete demo (input-menu option 5) writes `outputs/test_output.txt`.
- `report/` contains the written project report.

## Menu guide

### Input menu

| Choice | Action |
|---|---|
| 1 | Use Test 1: letter counts `A 3 B 5 C 6 D 9 E 15` |
| 2 | Use Test 2: `ABRACADABRA` |
| 3 | Enter a custom message |
| 4 | Enter custom letter counts |
| 5 | Run the complete demonstration on both test inputs and save the output |
| 0 | Exit |

After selecting an input, the algorithm menu lets you run Algorithms 1–5 individually, run all five in sequence, or display the step-count table.

### Algorithm modules

| # | Module | Responsibility |
|---:|---|---|
| 1 | `src/counting.py` | Count characters using a 128-entry count array and sort the non-zero frequencies using insertion sort |
| 2 | `src/huffman_tree.py` | Repeatedly merge the two lowest-frequency nodes to build the tree |
| 3 | `src/encoder.py` | Traverse the tree to create codes, then encode the message |
| 4 | `src/decoder.py` | Decode the bit string using the Huffman tree |
| 5 | `src/cost_report.py` | Compare ASCII, fixed-size, and Huffman storage costs, including the code table |

`src/node.py` defines the node used by the Huffman tree.

## Test inputs

- **Test 1:** `A:3, B:5, C:6, D:9, E:15`
- **Test 2:** `ABRACADABRA`

When Test 1 is selected, only frequencies are provided, not an original message. For the encoding and decoding demonstration, the application constructs a sample message containing each character repeated according to its frequency. This preserves the supplied frequencies.

## Main results

For Test 1, the encoded message requires 83 bits with Huffman coding, compared with 114 bits using a fixed-size code and 304 bits using ASCII. Including the code table, the totals are 137, 169, and 304 bits respectively.

For `ABRACADABRA`, the message requires 23 Huffman bits. Including the table, Huffman requires 77 bits, compared with 88 bits for both ASCII and the fixed-size method.

Huffman is not always the best choice for short messages. The cost report includes `ABCDE` as an example where the table overhead makes Huffman larger than ASCII.

See [`report/report.md`](report/report.md) for the detailed results, complexity analysis, and discussion.