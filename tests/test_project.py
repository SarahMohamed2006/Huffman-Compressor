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


if __name__ == "__main__":
    test_counting()