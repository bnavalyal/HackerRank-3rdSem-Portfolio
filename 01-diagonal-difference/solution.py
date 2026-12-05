"""
Problem 1: Diagonal Difference (HackerRank)
Topic: 2D Arrays / Matrices
Language: Python 3
Time Complexity: O(N) - Single pass over N rows (primary + secondary diagonal)
Space Complexity: O(1) - Constant auxiliary variables
"""

from typing import List


def diagonalDifference(arr: List[List[int]]) -> int:
    n = len(arr)
    primary_sum = 0
    secondary_sum = 0

    for i in range(n):
        primary_sum += arr[i][i]
        secondary_sum += arr[i][n - 1 - i]

    return abs(primary_sum - secondary_sum)


if __name__ == "__main__":
    # Test 1: Standard 3x3 matrix from problem sample
    m1 = [
        [11, 2, 4],
        [4, 5, 6],
        [10, 8, -12],
    ]
    assert diagonalDifference(m1) == 15

    # Test 2: 1x1 matrix edge case
    m2 = [[42]]
    assert diagonalDifference(m2) == 0

    # Test 3: Symmetric matrix with negative numbers
    m3 = [
        [-1, -2],
        [-3, -4],
    ]
    assert diagonalDifference(m3) == 0
    print("[PASS] 01-diagonal-difference: all local tests passed.")
