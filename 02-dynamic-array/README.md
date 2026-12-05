# 02. Dynamic Array

- **Platform:** HackerRank ([Problem Link](https://www.hackerrank.com/challenges/dynamic-array/problem))
- **Topic:** Data Structures / Vectors
- **Complexity:** Time `O(N + Q)` | Space `O(N)` (plus stored query values)

## Approach
Initializes `N` dynamic lists and maintains `last_answer = 0`. Each query computes `idx = (x ^ last_answer) % N` in `O(1)` time, either appending `y` to `arr[idx]` (type 1) or updating `last_answer = arr[idx][y % len(arr[idx])]` (type 2).
