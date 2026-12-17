from src.node import Node

def node_label(node):
    if node.char is not None:
        return node.char

    return node_label(node.left) + node_label(node.right)

def build_huffman_tree(sorted_pairs):
    nodes = []

    for char, freq in sorted_pairs:
        nodes.append(Node(char, freq))

    comparisons = 0
    additions = 0
    merge_steps = []

    nodes.sort(key=lambda node: (node.freq, node.min_char))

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
            "total": total
        })

        nodes.append(parent)

        i = len(nodes) - 1

        while i > 0:
            comparisons += 1

            previous = nodes[i - 1]
            current = nodes[i]

            if (previous.freq, previous.min_char) <= (
                current.freq, current.min_char
            ):
                break

            nodes[i], nodes[i - 1] = nodes[i - 1], nodes[i]
            i -= 1

    root = nodes[0] if nodes else None

    return root, comparisons, additions, merge_steps


def print_merge_steps(merge_steps):
    print("\nHuffman Tree Construction")

    for i, step in enumerate(merge_steps, 1):
        print(
            f"Round {i}: "
            f"{step['left']}({step['left_freq']}) + "
            f"{step['right']}({step['right_freq']}) = "
            f"{step['total']}"
        )