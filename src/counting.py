"""Algorithm 1: letter counting and sorting 
"""

K = 128 


def count_letters(message):
    c = [0] * K
    for ch in message:
        code = ord(ch)
        if code >= K:
            raise ValueError(f"not an ASCII character: {ch!r}")
        c[code] += 1
    return c


def to_pairs(c):
    pairs = []
    for code in range(K):
        if c[code] > 0:
            pairs.append((chr(code), c[code]))
    return pairs


def insertion_sort(pairs):

    a = list(pairs)
    comparisons = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j][1] <= key[1]:
                break
            a[j + 1] = a[j]  
            j -= 1
        a[j + 1] = key
    return a, comparisons


def count_and_sort(message):
    """The whole algorithm """
    return insertion_sort(to_pairs(count_letters(message)))


def show(title, pairs):
    print(title)
    for letter, count in pairs:
        print(f"  {letter!r}: {count}")


if __name__ == "__main__":
    message = input("Message (Enter = ABRACADABRA): ") or "ABRACADABRA"

    before = to_pairs(count_letters(message))
    after, comparisons = insertion_sort(before)

    show("Counts (count array order):", before)
    show("Sorted by count (insertion sort):", after)
    print("Characters read (n):", len(message))
    print("Different letters (d):", len(after))
    print("Comparisons:", comparisons)
