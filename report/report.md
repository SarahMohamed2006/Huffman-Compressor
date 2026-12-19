# Huffman Compressor: when is Huffman worth it?

## Team and algorithm owners
| # | Algorithm | Owner | Student ID |
|:-:|-----------|-------|:-:|
| 1 | Letter counting and sorting | Salma Maher Ali Barakat | 2401245262 |
| 2 | Huffman tree | Sara Mohamed Ibrahim Abdelqawy | 2401247560 |
| 3 | Codes and encoder | Renad Adel Abdelfattah Mohamed | 2401247764 |
| 4 | Decoder | Roqaia Hossam Soliman Hassan | 2401246201 |
| 5 | Cost report | Shahd Ahmed Farghaly Ahmed | 2401248124 |

## What we built
One program (`python main.py`) that counts the letters (count array, then insertion sort), builds the Huffman tree, gives every letter a code (left = 0, right = 1), encodes the message, decodes it back, and compares three ways to store the message: ASCII (8 bits per letter), a fixed-size code (⌈log₂ d⌉ bits per letter) and Huffman. Every method is shown without the table and with the table the receiver needs. n = letters in the message, d = different letters.

## What we found
| Text | n | d | ASCII | Fixed (with table) | Huffman (with table) | Best |
|------|:-:|:-:|:-:|:-:|:-:|:-:|
| Test 1 (counts A 3, B 5, C 6, D 9, E 15) | 38 | 5 | 304 | 169 | 137 | Huffman |
| `ABRACADABRA` | 11 | 5 | 88 | 88 | 77 | Huffman |
| `ABRACADABRA` × 20 | 220 | 5 | 1760 | 715 | 514 | Huffman |
| `ABCDE` | 5 | 5 | 40 | 70 | 64 | ASCII |
| `HUFFMAN CODING IS FUN` | 21 | 13 | 168 | 240 | 230 | ASCII |
| `AAAA` | 4 | 1 | 32 | 13 | 13 | Huffman and fixed (tie) |

- **The message gets much smaller.** On `ABRACADABRA` the message alone is 23 bits for Huffman, 33 for the fixed code and 88 for ASCII. On Test 1 it is 83 bits against 114 and 304.
- **The table is the catch.** Huffman needs d × 8 bits for the letters plus the sum of the code lengths. For `ABRACADABRA` that is 54 bits, more than twice the message itself (23). The saving is 88 − 77 = 11 bits only.
- **Repeating the same text makes the table cheap.** With the message repeated 20 times the table is still 54 bits, but the message is 460, so Huffman wins by a wide margin (514 against 1760).
- **Huffman can lose.** `ABCDE` has no repeated letter, so every code is long and the table costs 52 bits for a 12-bit message: 64 bits against 40 for plain ASCII. `HUFFMAN CODING IS FUN` is longer, but 13 different letters with almost no repeats still make Huffman lose (230 against 168).
- **A fixed-size code is a strong rival.** When all the letters are about equally common, Huffman codes are about as long as the fixed ones, so Huffman gains almost nothing but still pays for a bigger table.
- **The decoder is always correct.** `decode(encode(text)) = text` passed on 3 texts, including a text with one letter only.

## Cost of the steps (from the counts table the program prints: menu option 7, saved in `outputs/test_output.txt`)
Counting is Θ(n + k). Insertion sort of the d counts is Θ(d) at best and Θ(d²) at worst (4 comparisons on sorted Test 1, 8 on Test 2). The tree needs d − 1 merges and, with our sorted list, O(d²) reinsertion comparisons. Walking the tree visits 2d − 1 nodes, Θ(d). Encoding is Θ(n) and decoding is Θ(b) for b bits. Since d is at most 128, the tree work is tiny next to reading the message, so the cost that decides is the bits, not the steps.

## When we would choose each method
- **Huffman:** a long message, or many messages sent with the same table, where some letters are much more common than others (`ABRACADABRA` repeated 20 times costs 514 bits with the table against 1760 for ASCII).
- **Fixed-size code:** a short message with few different letters, or letters that are all about equally common. It is simple, and its table is smaller.
- **Plain ASCII:** a very short message with many different letters and few repeats (`ABCDE`). No table is needed and nothing is lost.

**Rule we used:** count the letters first, run the cost report, and send with Huffman only if its total with the table is smaller than the other two.