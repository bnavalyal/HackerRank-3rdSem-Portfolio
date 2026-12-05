"""
Problem 4: Compare the Triplets (HackerRank)
Topic: Basic Implementation
Language: Python 3
Time Complexity: O(1) - Fixed 3-element comparison
Space Complexity: O(1) - Two integer counters
"""

from typing import List


def compareTriplets(a: List[int], b: List[int]) -> List[int]:
    alice_score = 0
    bob_score = 0

    for x, y in zip(a, b):
        if x > y:
            alice_score += 1
        elif y > x:
            bob_score += 1

    return [alice_score, bob_score]


if __name__ == "__main__":
    assert compareTriplets([5, 6, 7], [3, 6, 10]) == [1, 1]
    assert compareTriplets([17, 28, 30], [99, 16, 8]) == [2, 1]
    assert compareTriplets([10, 10, 10], [10, 10, 10]) == [0, 0]
    print("[PASS] 04-compare-the-triplets: all local tests passed.")
