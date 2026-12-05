"""
Problem 5: Sparse Arrays (HackerRank)
Topic: Hash Maps / Strings
Language: Python 3
Time Complexity: O(N + Q) - Builds frequency dictionary in O(N) and answers Q queries in O(1) avg each
Space Complexity: O(N) - Stores distinct strings and their counts in a hash map
"""

from collections import Counter
from typing import List


def matchingStrings(stringList: List[str], queries: List[str]) -> List[int]:
    freq = Counter(stringList)
    return [freq[q] for q in queries]


if __name__ == "__main__":
    s1 = ["aba", "baba", "aba", "xzxb"]
    q1 = ["aba", "xzxb", "ab"]
    assert matchingStrings(s1, q1) == [2, 1, 0]

    s2 = ["def", "de", "fgh"]
    q2 = ["de", "lmn", "fgh"]
    assert matchingStrings(s2, q2) == [1, 0, 1]

    assert matchingStrings([], ["a", "b"]) == [0, 0]
    print("[PASS] 05-sparse-arrays: all local tests passed.")
