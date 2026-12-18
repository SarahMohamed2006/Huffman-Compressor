from src.counting import count_and_sort
from src.huffman_tree import build_huffman_tree

# Step 1: codes
def walk(node, prefix, codes):
    if node.char is not None:
        codes[node.char] = prefix
        return 1
    visits = 1
    visits += walk(node.left, prefix + "0", codes)
    visits += walk(node.right, prefix + "1", codes)
    return visits

def build_codes(root):
    codes = {}
    if root is None: return codes, 0
    if root.char is not None:
        codes[root.char] = "0"
        return codes, 1
    visits = walk(root, "", codes)
    return codes, visits

# Step 2: encoder
def encode(message, codes):
    parts = []
    steps = 0
    for ch in message:
        parts.append(codes[ch])
        steps += 1

    bits = "".join(parts)

    return bits, steps

# Letter table:
def total_bits_from_counts(pairs, codes):
    """sum of count * code length (works when we only have counts)."""
    total = 0
    for letter, count in pairs:
        total += count * len(codes[letter])
    return total

def print_letter_table(pairs, codes):
    print(f"{'letter':<8}{'count':<8}{'code':<12}{'length':<8}{'bits':<6}")
    for letter, count in pairs:
        code = codes[letter]
        print(f"{letter!r:<8}{count:<8}{code:<12}{len(code):<8}{count * len(code):<6}")
    print("Total bits:", total_bits_from_counts(pairs, codes))