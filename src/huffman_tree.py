from src.node import Node

def node_label(node):
    if node.char is not None:
        return node.char

    return node_label(node.left) + node_label(node.right)


def _key(node):
    return (node.freq, node.min_char)

def build_huffman_tree(sorted_pairs):
    # sorted_pairs must be sorted by frequency in ascending order

    nodes = [Node(char, freq) for char, freq in sorted_pairs]

    comparisons = 0
    additions = 0
    merge_steps = []

    while len(nodes) > 1:

        left = nodes.pop(0)
        right = nodes.pop(0)

        total = left.freq + right.freq
        additions += 1

        parent = Node(None, total, left, right)

        merge_steps.append({
            "left": node_label(left),
            "left_freq": left.freq,
            "right": node_label(right),
            "right_freq": right.freq,
            "total": total,
        })

        nodes.append(parent)

        i = len(nodes) - 1

        while i > 0:
            comparisons += 1

            if _key(nodes[i - 1]) <= _key(nodes[i]):
                break

            nodes[i], nodes[i - 1] = nodes[i - 1], nodes[i]
            i -= 1

    # Get final root
    root = nodes[0] if nodes else None

    return root, comparisons, additions, merge_steps

def print_merge_steps(merge_steps, root):

    print("\nHuffman Tree Construction")

    for i, step in enumerate(merge_steps, 1):
        print(
            f"Round {i}: "
            f"{step['left']}({step['left_freq']}) + "
            f"{step['right']}({step['right_freq']}) = "
            f"{step['total']}"
        )

    if root is not None:
        print(f"\nRoot: {node_label(root)} ({root.freq})")
    else:
        print("\nRoot: None")
