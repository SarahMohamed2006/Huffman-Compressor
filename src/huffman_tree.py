from src.node import Node

def node_label(node):
    if node.char is not None:
        return node.char
    return node_label(node.left) + node_label(node.right)


def _key(node):
    return (node.freq, node.min_char)


def _insertion_sort(nodes):

    for i in range(1, len(nodes)):
        cur = nodes[i]
        j = i - 1
        while j >= 0 and _key(nodes[j]) > _key(cur):
            nodes[j + 1] = nodes[j]
            j -= 1
        nodes[j + 1] = cur


def build_huffman_tree(sorted_pairs):
    nodes = [Node(char, freq) for char, freq in sorted_pairs]
    _insertion_sort(nodes)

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

    root = nodes[0] if nodes else None
    return root, comparisons, additions, merge_steps


def print_merge_steps(merge_steps):
    print("\nHuffman Tree Construction")
    for i, s in enumerate(merge_steps, 1):
        print(f"Round {i}: {s['left']}({s['left_freq']}) + "
              f"{s['right']}({s['right_freq']}) = {s['total']}")