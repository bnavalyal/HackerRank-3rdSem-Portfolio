# 01. Diagonal Difference

- **Platform:** HackerRank ([Problem Link](https://www.hackerrank.com/challenges/diagonal-difference/problem))
- **Topic:** 2D Arrays / Matrices
- **Complexity:** Time `O(N)` | Space `O(1)`

## Approach
Instead of scanning all `N x N` cells in `O(N^2)` time, a single loop from `i = 0` to `N - 1` directly reads the primary diagonal element `arr[i][i]` and the secondary diagonal element `arr[i][N - 1 - i]`, returning `abs(primary_sum - secondary_sum)`.
