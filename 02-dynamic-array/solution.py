"""
Problem 2: Dynamic Array (HackerRank)
Topic: Data Structures / Vectors (Nested Sequences & Bitwise XOR)
Language: Python 3
Time Complexity: O(N + Q) - Initializes N empty sequences and processes Q queries in O(1) each
Space Complexity: O(N + total appended elements) - O(N) sequence array overhead
"""

from typing import List


def dynamicArray(n: int, queries: List[List[int]]) -> List[int]:
    arr = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for q_type, x, y in queries:
        idx = (x ^ last_answer) % n
        if q_type == 1:
            arr[idx].append(y)
        elif q_type == 2:
            seq = arr[idx]
            last_answer = seq[y % len(seq)]
            answers.append(last_answer)

    return answers


if __name__ == "__main__":
    # Test 1: Official HackerRank sample
    sample_queries = [
        [1, 0, 5],
        [1, 1, 7],
        [1, 0, 3],
        [2, 1, 0],
        [2, 1, 1],
    ]
    assert dynamicArray(2, sample_queries) == [7, 3]

    # Test 2: Single sequence edge case (n = 1)
    assert dynamicArray(1, [[1, 0, 99], [2, 0, 5]]) == [99]
    print("[PASS] 02-dynamic-array: all local tests passed.")
