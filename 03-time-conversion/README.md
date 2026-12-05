# 03. Time Conversion

- **Platform:** HackerRank ([Problem Link](https://www.hackerrank.com/challenges/time-conversion/problem))
- **Topic:** Strings & Logic
- **Complexity:** Time `O(1)` | Space `O(1)`

## Approach
Slices the fixed 10-character `hh:mm:ssAM/PM` timestamp into hour, `:mm:ss`, and period (`AM`/`PM`). Maps `12 AM -> 00`, keeps `12 PM -> 12`, adds `12` for `1 PM..11 PM`, and formats the 24-hour string in constant time.
