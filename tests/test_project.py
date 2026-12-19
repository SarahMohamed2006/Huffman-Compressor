"""The project's test inputs """

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_1():
    return [("A", 3), ("B", 5), ("C", 6), ("D", 9), ("E", 15)]


def test_2():

    return "ABRACADABRA"


def test_counting():

    from src.counting import count_and_sort

    result, comparisons = count_and_sort(test_2())
    print("Sorted counts:", result)
    print("Comparisons:", comparisons)


def test_huffman():
    from src.counting import count_and_sort, insertion_sort
    from src.huffman_tree import build_huffman_tree, print_merge_steps

    # Test 1: given letter counts
    pairs, _ = insertion_sort(test_1())
    root, comparisons, additions, merge_steps = build_huffman_tree(pairs)

    print("\nTest 1: Huffman Tree")
    print_merge_steps(merge_steps, root)

    assert root is not None
    assert root.freq == 38
    assert additions == 4
    assert len(merge_steps) == 4

    expected_merges = [
    ("A", 3, "B", 5, 8),
    ("C", 6, "AB", 8, 14),
    ("D", 9, "CAB", 14, 23),
    ("E", 15, "DCAB", 23, 38)
    ]

    actual_merges = [
        (
            step["left"], step["left_freq"],
            step["right"], step["right_freq"],
            step["total"]
        )
        for step in merge_steps
    ]

    assert actual_merges == expected_merges
    print("Actual comparisons:", comparisons)
    assert comparisons == 6

    print("Comparisons:", comparisons)
    print("Additions:", additions)
    print("Test 1: PASSED")

    # Test 2: ABRACADABRA
    message = test_2()
    pairs, _ = count_and_sort(message)
    root, comparisons, additions, merge_steps = build_huffman_tree(pairs)

    print("\nTest 2: Huffman Tree")
    print_merge_steps(merge_steps, root)

    assert root is not None
    assert root.freq == len(message)
    assert additions == len(pairs) - 1
    assert len(merge_steps) == len(pairs) - 1

    print("Comparisons:", comparisons)
    print("Additions:", additions)
    print("Test 2: PASSED")

    print("\nHuffman Tree: all checks passed")

def test_encoder():

    from src.counting import count_and_sort
    from src.huffman_tree import build_huffman_tree
    from src.encoder import build_codes, encode, print_letter_table

# Test 1: letter counts 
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


def test_cost_report():
    from src.counting import count_and_sort, insertion_sort
    from src.huffman_tree import build_huffman_tree
    from src.encoder import build_codes
    from src.cost_report import cost_report, print_cost_report, huffman_worth_it, savings

    def run(pairs):
        # Algorithm 1 first: the tree needs the counts sorted (ascending)
        pairs, _ = insertion_sort(pairs)
        root, _, _, _ = build_huffman_tree(pairs)
        codes, _ = build_codes(root)
        return cost_report(pairs, codes)

    def totals(report):
        return [(m["message"], m["total"]) for m in report["methods"]]

    # Test 1: letter counts. ASCII, Fixed, Huffman = (without table, with table)
    report, steps = run(test_1())
    print("Test 1")
    print_cost_report(report)
    print("Steps counted:", steps)
    assert totals(report) == [(304, 304), (114, 169), (83, 137)]

    # Test 2: the message. Message bits are always 23; the table depends on the tie rule.
    pairs, _ = count_and_sort(test_2())
    report, steps = run(pairs)
    print("\nTest 2")
    print_cost_report(report)
    print("Steps counted:", steps)
    assert totals(report)[0] == (88, 88)
    assert totals(report)[1] == (33, 88)
    assert report["methods"][2]["message"] == 23
    assert report["methods"][2]["total"] == 77
    assert huffman_worth_it(report)

    # Worked example from Section 7: 160 / 115 / 97 bits
    report, _ = run([("A", 3), ("B", 5), ("C", 6), ("D", 4), ("E", 2)])
    assert totals(report) == [(160, 160), (60, 115), (45, 97)]

    # A text where Huffman is not worth it: ASCII 40 bits beats Huffman 64 bits
    pairs, _ = count_and_sort("ABCDE")
    report, _ = run(pairs)
    print("\nABCDE (Huffman not worth it)")
    print_cost_report(report)
    assert totals(report)[0] == (40, 40)
    assert report["methods"][2]["total"] == 64
    assert not huffman_worth_it(report)

    # Edge cases: one letter repeated, and the empty message
    pairs, _ = count_and_sort("AAAA")
    report, _ = run(pairs)
    assert totals(report) == [(32, 32), (4, 13), (4, 13)]
    report, _ = run([])
    assert totals(report) == [(0, 0), (0, 0), (0, 0)]
    # Savings against ASCII and the fixed-size code (negative = Huffman costs more)
    pairs, _ = count_and_sort(test_2())
    report, _ = run(pairs)
    ascii_save, fixed_save = savings(report)
    assert (ascii_save["message"], ascii_save["total"]) == (65, 11)
    assert (fixed_save["message"], fixed_save["total"]) == (10, 11)
    pairs, _ = count_and_sort("ABCDE")
    report, _ = run(pairs)
    assert savings(report)[0]["total"] == -24

    # Worth it = Huffman beats BOTH other methods; a tie with fixed is not worth it
    pairs, _ = count_and_sort("AAAA")
    report, _ = run(pairs)
    assert not huffman_worth_it(report)
    pairs, _ = count_and_sort("ABRACADABRA" * 20)
    report, _ = run(pairs)
    assert huffman_worth_it(report)

    print("\nCost report: all checks passed")


if __name__ == "__main__":
    test_counting()
    test_huffman()
    test_encoder()
    test_decoder()
    test_cost_report()