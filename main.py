"""Huffman Compressor - the menu. The whole project runs from here:  python main.py

Step 1: choose the input (Test 1, Test 2, your own message, your own counts).
Step 2: choose the algorithm (1-5) or run all five in order.

Each algorithm takes the output of the one before it:
  1 counting.py      -> sorted (letter, count) pairs
  2 huffman_tree.py  -> tree root + merge steps
  3 encoder.py       -> codes + bits
  4 decoder.py       -> text back from the bits
  5 cost_report.py   -> ASCII / fixed-size / Huffman totals
"""

import io
import os
import sys
from contextlib import redirect_stdout

from src.counting import K, count_letters, to_pairs, insertion_sort
from src.huffman_tree import build_huffman_tree, print_merge_steps
from src.encoder import build_codes, encode, print_letter_table
from src.decoder import decode
from src.cost_report import (
    cost_report, print_cost_report, huffman_worth_it, NOT_WORTH_IT_TEXT,
)

TEST_1_NAME = "Test 1 - letter counts (A 3, B 5, C 6, D 9, E 15)"
TEST_2_NAME = 'Test 2 - message "ABRACADABRA"'
TEST_1 = [("A", 3), ("B", 5), ("C", 6), ("D", 9), ("E", 15)]
TEST_2 = "ABRACADABRA"
DECODER_TEXTS = ["ABRACADABRA", "AAAA", "HUFFMAN CODING IS FUN"]
SAMPLE_LIMIT = 100000      # largest sample message we build from counts

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "outputs", "test_output.txt")

ALGORITHM_NAMES = {
    1: "Letter counting and sorting",
    2: "Huffman tree",
    3: "Codes and encoder",
    4: "Decoder",
    5: "Cost report",
}


# ---------------------------------------------------------------- helpers

def header(title):
    print("\n" + "=" * 64)
    print(title)
    print("=" * 64)


def parse_counts(line):
    tokens = line.replace("=", " ").replace(",", " ").split()
    if len(tokens) == 0 or len(tokens) % 2 != 0:
        raise ValueError("write pairs: letter count letter count ...")
    pairs = []
    seen = set()
    for i in range(0, len(tokens), 2):
        letter, count = tokens[i], tokens[i + 1]
        if len(letter) != 1:
            raise ValueError(f"letter must be one character: {letter!r}")
        if letter in seen:
            raise ValueError(f"letter repeated: {letter!r}")
        if not count.isdigit() or int(count) <= 0:
            raise ValueError(f"count must be a positive whole number: {count!r}")
        seen.add(letter)
        pairs.append((letter, int(count)))
    return pairs


def sample_message(pairs):
    """Counts have no message, so for the encoder/decoder we build one:
    every letter repeated 'count' times. It has exactly the same counts."""
    if sum(count for _, count in pairs) > SAMPLE_LIMIT:
        return None
    return "".join(letter * count for letter, count in pairs)


def prepare(name, message=None, counts=None):
    """Run algorithms 1-5 quietly, one after the other, and keep every output.
    The menu then prints the part the person asks for."""
    st = {"name": name, "message": message}

    # Algorithm 1
    if message is not None:
        given = to_pairs(count_letters(message))      # count-array order
        st["count_steps"] = len(message) + K          # n increments + k cells read
    else:
        given = list(counts)
        st["count_steps"] = None
    pairs, sort_comps = insertion_sort(given)
    st.update(given=given, pairs=pairs, sort_comps=sort_comps)

    # Algorithm 2
    root, tree_comps, tree_adds, merges = build_huffman_tree(pairs)
    st.update(root=root, tree_comps=tree_comps, tree_adds=tree_adds, merges=merges)

    # Algorithm 3
    codes, walk_visits = build_codes(root)
    st.update(codes=codes, walk=walk_visits)
    text = message if message is not None else sample_message(pairs)
    st["text"] = text
    st["is_sample"] = message is None
    if text is not None:
        bits, enc_steps = encode(text, codes)
        st.update(bits=bits, enc_steps=enc_steps)

        # Algorithm 4
        decoded, dec_steps = decode(bits, root)
        st.update(decoded=decoded, dec_steps=dec_steps, ok=(decoded == text))
    else:
        st.update(bits=None, enc_steps=None, decoded=None, dec_steps=None, ok=None)

    # Algorithm 5
    report, cost_steps = cost_report(pairs, codes)
    st.update(report=report, cost_steps=cost_steps)
    return st


def short(text, limit=70):
    return text if len(text) <= limit else text[:limit] + "..."


def draw_tree(node, indent="", label=""):
    """Print the tree sideways: 0 = left edge, 1 = right edge."""
    if node is None:
        return
    if node.char is not None:
        print(f"{indent}{label}{node.char!r} ({node.freq})")
        return
    print(f"{indent}{label}* ({node.freq})")
    draw_tree(node.left, indent + "    ", "0: ")
    draw_tree(node.right, indent + "    ", "1: ")


# ------------------------------------------------------- the 5 algorithms

def show_counting(st):
    header("ALGORITHM 1 - Letter counting and sorting")
    d = len(st["pairs"])
    if st["message"] is not None:
        print("Message:", repr(short(st["message"])))
        print(f"Count array c (k = {K}), non-zero cells:")
        for letter, count in st["given"]:
            print(f"  c[{letter!r}] = {count}")
        n = len(st["message"])
        print(f"Counting steps: n + k = {n} + {K} = {st['count_steps']}")
    else:
        print("Input: letter counts as given (no message to count).")
        print("Given order:", st["given"])
    print()
    print("Sorted by count (insertion sort):")
    for letter, count in st["pairs"]:
        print(f"  {letter!r}: {count}")
    print(f"Different letters d = {d}")
    best, worst = max(d - 1, 0), d * (d - 1) // 2
    print(f"Insertion sort comparisons: {st['sort_comps']}  "
          f"(best case d-1 = {best}, worst case d(d-1)/2 = {worst})")


def show_tree(st):
    header("ALGORITHM 2 - Huffman tree")
    print("Input (from algorithm 1, sorted):", st["pairs"])
    print_merge_steps(st["merges"])
    root = st["root"]
    print("Root frequency:", root.freq if root else 0)
    print("\nThe tree (0 = left, 1 = right):")
    draw_tree(root)
    d = len(st["pairs"])
    print(f"\nMerges: {len(st['merges'])} (d - 1 = {max(d - 1, 0)}), "
          f"additions: {st['tree_adds']}, reinsertion comparisons: {st['tree_comps']}")


def show_codes(st):
    header("ALGORITHM 3 - Codes and encoder")
    print("Letter table (left = 0, right = 1):")
    print_letter_table(st["pairs"], st["codes"])
    d = len(st["pairs"])
    print(f"Tree nodes visited while walking: {st['walk']} (2d - 1 = {max(2 * d - 1, 0)})")
    if st["text"] is None:
        print("(counts are too large to build a sample message)")
        return
    print()
    if st["is_sample"]:
        print("Counts have no message, so a sample message with the same counts is encoded:")
        print("Sample:", repr(short(st["text"])))
    else:
        print("Message:", repr(short(st["text"])))
    print("Bits:", short(st["bits"], 90), f"({len(st['bits'])} bits)")
    print(f"Letters encoded: {st['enc_steps']}")


def show_decoder(st, extras=True):
    header("ALGORITHM 4 - Decoder")
    if st["text"] is None:
        print("(counts are too large to build a sample message)")
    else:
        print("Bits (from algorithm 3):", short(st["bits"], 90), f"({len(st['bits'])} bits)")
        print("Decoded:", repr(short(st["decoded"])), "->", "OK" if st["ok"] else "FAIL")
        what = "sample message" if st["is_sample"] else "message"
        print(f"decode(encode({what})) = {what}:", st["ok"])
        print(f"Bits read: {st['dec_steps']}")
    if extras:
        decoder_check()


def show_cost(st, extras=True):
    header("ALGORITHM 5 - Cost report")
    print_cost_report(st["report"])
    print(f"Huffman worth it? {huffman_worth_it(st['report'])}")
    print(f"Steps counted (additions): {st['cost_steps']}")
    if extras:
        not_worth_it()


def decoder_check():
    header("Decoder check: decode(encode(text)) = text on 3 texts")
    all_ok = True
    for text in DECODER_TEXTS:
        st = prepare("check", message=text)
        all_ok = all_ok and st["ok"]
        print(f"{text!r:<30} bits={len(st['bits']):<4} steps={st['dec_steps']:<4} "
              f"{'OK' if st['ok'] else 'FAIL'}")
    print("All passed" if all_ok else "SOME FAILED")


def not_worth_it():
    header(f"Cost report: a text where Huffman is not worth it ({NOT_WORTH_IT_TEXT!r})")
    st = prepare("not worth it", message=NOT_WORTH_IT_TEXT)
    print_cost_report(st["report"])
    print("Huffman worth it?", huffman_worth_it(st["report"]))


def run_algorithm(number, st, extras=True):
    if number == 1:
        show_counting(st)
    elif number == 2:
        show_tree(st)
    elif number == 3:
        show_codes(st)
    elif number == 4:
        show_decoder(st, extras)
    elif number == 5:
        show_cost(st, extras)


def run_all_five(st, extras=True):
    header("INPUT: " + st["name"])
    for number in range(1, 6):
        run_algorithm(number, st, extras)


# ------------------------------------------------------------ counts table

def table_rows(st):
    """(step, Theta, counted, formula text, formula value or range) for one input."""
    d = len(st["pairs"])
    width = st["report"]["width"]
    rows = []

    if st["count_steps"] is not None:
        n = len(st["message"])
        rows.append(("1 Counting (count array)", "Theta(n + k)",
                     st["count_steps"], f"n+k = {n}+{K}", (n + K, n + K)))
    else:
        rows.append(("1 Counting (count array)", "Theta(n + k)", None, "counts given", None))

    rows.append(("1 Insertion sort (comparisons)", "best Theta(d), worst Theta(d^2)",
                 st["sort_comps"], "d-1 .. d(d-1)/2",
                 (max(d - 1, 0), d * (d - 1) // 2)))
    rows.append(("2 Huffman tree: additions", "d - 1",
                 st["tree_adds"], f"d-1 = {max(d - 1, 0)}", (max(d - 1, 0),) * 2))
    bound = max((d - 1) * (d - 2) // 2, 0)
    rows.append(("2 Huffman tree: reinsert comps", "O(d^2)",
                 st["tree_comps"], f"<= (d-1)(d-2)/2 = {bound}", (0, bound)))
    rows.append(("3 Walk the tree (nodes visited)", "2d - 1 = Theta(d)",
                 st["walk"], f"2d-1 = {max(2 * d - 1, 0)}", (max(2 * d - 1, 0),) * 2))
    if st["text"] is not None:
        rows.append(("3 Encode (letters)", "Theta(n)",
                     st["enc_steps"], f"n = {len(st['text'])}", (len(st["text"]),) * 2))
        rows.append(("4 Decode (bits read)", "Theta(b)",
                     st["dec_steps"], f"b = {len(st['bits'])}", (len(st["bits"]),) * 2))
    else:
        rows.append(("3 Encode (letters)", "Theta(n)", None, "too large", None))
        rows.append(("4 Decode (bits read)", "Theta(b)", None, "too large", None))
    exp = 3 * d + width - 1
    rows.append(("5 Cost report (additions)", "3d + log2(d) - 1 = Theta(d)",
                 st["cost_steps"], f"3d+w-1 = {exp}", (exp, exp)))
    return rows


def counts_table(states):
    """Steps we counted next to the Theta / recurrence from the sections."""
    header("Counts table: steps counted vs the Theta from the sections")
    all_rows = [table_rows(st) for st in states]
    names = [f"{st['name'].split(' - ')[0]} (d={len(st['pairs'])})" for st in states]
    line = f"{'Algorithm / step':<33}{'Theta':<33}"
    for name in names:
        line += f"{name:<34}"
    print(line)
    print("-" * len(line))
    for i in range(len(all_rows[0])):
        step, theta = all_rows[0][i][0], all_rows[0][i][1]
        line = f"{step:<33}{theta:<33}"
        for rows in all_rows:
            _, _, counted, text, span = rows[i]
            if counted is None:
                cell = f"- ({text})"
            else:
                ok = span is not None and span[0] <= counted <= span[1]
                cell = f"{counted}  [{text}] {'ok' if ok else 'CHECK'}"
            line += f"{cell:<34}"
        print(line)
    print("\nk = 128 letters in the count array, n = letters in the message, d = different "
          "letters,\nb = bits, w = fixed-code width = ceil(log2 d).")
    if any(st["is_sample"] for st in states):
        print("Inputs given as counts use a sample message built from those counts "
              "for the encode/decode rows.")


# --------------------------------------------------------------- the menus

def run_everything():
    """Every required output on the test input. Printed and saved to outputs/."""
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        t1 = prepare(TEST_1_NAME, counts=TEST_1)
        t2 = prepare(TEST_2_NAME, message=TEST_2)
        run_all_five(t1, extras=False)
        run_all_five(t2, extras=False)
        decoder_check()
        not_worth_it()
        counts_table([t1, t2])
    text = buffer.getvalue()
    print(text)
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"\n(saved to {os.path.relpath(OUTPUT_FILE, BASE_DIR)})")


MAIN_MENU = """
================ HUFFMAN COMPRESSOR ================
 Choose the input:
 1  Test 1 - letter counts (A 3, B 5, C 6, D 9, E 15)
 2  Test 2 - message "ABRACADABRA"
 3  Type my own message
 4  Type my own letter counts
 5  Run everything on both tests + counts table (saved to outputs/)
 0  Exit
"""

ALGORITHM_MENU = """
---------- Input: {name} ----------
 Choose the algorithm:
 1  Algorithm 1 - Letter counting and sorting
 2  Algorithm 2 - Huffman tree
 3  Algorithm 3 - Codes and encoder
 4  Algorithm 4 - Decoder
 5  Algorithm 5 - Cost report
 6  Run all five in order
 7  Counts table for this input
 0  Back to the input menu
"""


def algorithm_menu(st):
    while True:
        print(ALGORITHM_MENU.format(name=short(st["name"], 50)))
        try:
            choice = input("Algorithm: ").strip()
        except EOFError:
            return False
        if choice == "0":
            return True
        if choice in ("1", "2", "3", "4", "5"):
            run_algorithm(int(choice), st)
        elif choice == "6":
            run_all_five(st)
        elif choice == "7":
            counts_table([st])
        else:
            print("Please choose 0-7.")


def main():
    while True:
        print(MAIN_MENU)
        try:
            choice = input("Input: ").strip()
        except EOFError:
            break
        try:
            if choice == "1":
                st = prepare(TEST_1_NAME, counts=TEST_1)
            elif choice == "2":
                st = prepare(TEST_2_NAME, message=TEST_2)
            elif choice == "3":
                message = input("Message: ")
                if message == "":
                    print("Empty message.")
                    continue
                st = prepare("your message " + repr(short(message, 30)), message=message)
            elif choice == "4":
                pairs = parse_counts(input("Counts (e.g. A 3 B 5 C 6): "))
                st = prepare("your letter counts", counts=pairs)
            elif choice == "5":
                run_everything()
                continue
            elif choice == "0":
                break
            else:
                print("Please choose 0-5.")
                continue
        except ValueError as error:
            print("Input error:", error)
            continue
        except EOFError:
            break
        if not algorithm_menu(st):
            break
    print("Bye.")


if __name__ == "__main__":
    sys.exit(main())
