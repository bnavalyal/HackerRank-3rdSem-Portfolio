# 04. Compare the Triplets

- **Platform:** HackerRank ([Problem Link](https://www.hackerrank.com/challenges/compare-the-triplets/problem))
- **Topic:** Basic Implementation
- **Complexity:** Time `O(1)` | Space `O(1)`

## Approach
Iterates over the 3 paired elements `(a[i], b[i])` using `zip(a, b)`, incrementing Alice's score when `a[i] > b[i]`, Bob's score when `b[i] > a[i]`, and skipping ties.
