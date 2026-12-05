# 05. Sparse Arrays

- **Platform:** HackerRank ([Problem Link](https://www.hackerrank.com/challenges/sparse-arrays/problem))
- **Topic:** Hash Maps / Strings
- **Complexity:** Time `O(N + Q)` | Space `O(N)`

## Approach
Precomputes string frequencies using `collections.Counter(stringList)` in `O(N)` time rather than scanning `stringList` for every query (`O(N * Q)`). Each of the `Q` queries is then answered via `O(1)` average hash lookup.
