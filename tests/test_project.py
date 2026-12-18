"""The project's test inputs """

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_1():
    """Test 1: letter counts."""
    return [("A", 3), ("B", 5), ("C", 6), ("D", 9), ("E", 15)]


def test_2():

    return "ABRACADABRA"


def test_counting():

    from src.counting import count_and_sort

    result, comparisons = count_and_sort(test_2())
    print("Sorted counts:", result)
    print("Comparisons:", comparisons)

def test_encoder():

    from src.counting import count_and_sort
    from src.huffman_tree import build_huffman_tree
    from src.encoder import build_codes, encode, print_letter_table

# Test 1: letter counts (no message, so only the codes and the total bits)
    pairs = test_1()
    root, _, _, _ = build_huffman_tree(pairs)
    codes, visits = build_codes(root)
    print("Test 1 codes:", codes)
    print_letter_table(pairs, codes)
    print("Nodes visited:", visits)

    # Test 2: the message
    message = test_2()
    pairs, _ = count_and_sort(message)
    root, _, _, _ = build_huffman_tree(pairs)
    codes, visits = build_codes(root)
    bits, steps = encode(message, codes)
    print("Test 2 codes:", codes)
    print_letter_table(pairs, codes)
    print("Bits:", bits)
    print("Nodes visited:", visits, "| Letters encoded:", steps)

def test_decoder():
    from src.counting import count_and_sort
    from src.huffman_tree import build_huffman_tree
    from src.encoder import build_codes, encode
    from src.decoder import decode

    def round_trip(text):
        pairs, _ = count_and_sort(text)
        root, _, _, _ = build_huffman_tree(pairs)
        codes, _ = build_codes(root)
        bits, _ = encode(text, codes)
        decoded, steps = decode(bits, root)
        ok = decoded == text
        print(f"{text!r:<30} bits={len(bits):<4} steps={steps:<4} {'OK' if ok else 'FAIL'}")
        return ok

    texts = ["ABRACADABRA", "AAAA", "HUFFMAN CODING IS FUN"]
    results = [round_trip(t) for t in texts]
    print ("All passed" if all(results) else "SOME FAILED")


if __name__ == "__main__":
    test_counting()
    test_encoder()
    test_decoder()