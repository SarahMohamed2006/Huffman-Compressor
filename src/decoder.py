def decode(bits, root):
    if root is None:
        return "", 0
    if root.char is not None:
        return root.char * len(bits), len(bits)
    
    out = []
    node = root
    steps = 0
    for b in bits:
        node = node.left if b == "0" else node.right
        steps+=1
        if node.char is not None:
            out.append(node.char)
            node = root
    if node is not root:
        raise ValueError("bits end in the middle of a code")
    return "".join(out), steps