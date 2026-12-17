class Node:
    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

        if char is not None:
            self.min_char = char
        else:
            self.min_char = min(left.min_char, right.min_char)
