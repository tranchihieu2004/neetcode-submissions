class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        result = {
            "b": 0,
            "a": 0,
            "l": 0,
            "o": 0,
            "n": 0
        }

        for c in text:
            if c in result:
                result[c] += 1

        count = min(
            result["b"],
            result["a"],
            result["l"] // 2,
            result["o"] // 2,
            result["n"]
        )

        return count