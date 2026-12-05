"""
Problem 3: Time Conversion (HackerRank)
Topic: Strings & Logic
Language: Python 3
Time Complexity: O(1) - Fixed 10-character string slicing and formatting
Space Complexity: O(1) - Constant-size output string
"""


def timeConversion(s: str) -> str:
    period = s[-2:]
    hour = int(s[:2])
    rest = s[2:8]

    if period == "AM":
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02d}{rest}"


if __name__ == "__main__":
    assert timeConversion("07:05:45PM") == "19:05:45"
    assert timeConversion("12:01:00PM") == "12:01:00"
    assert timeConversion("12:01:00AM") == "00:01:00"
    assert timeConversion("12:00:00AM") == "00:00:00"
    assert timeConversion("12:00:00PM") == "12:00:00"
    assert timeConversion("01:00:00AM") == "01:00:00"
    print("[PASS] 03-time-conversion: all local tests passed.")
