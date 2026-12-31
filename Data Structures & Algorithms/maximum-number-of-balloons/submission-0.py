class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        result = {}

        for i in range(len(text)):
            if text[i] not in result:
                result[text[i]] = 1
            else:
                result[text[i]] += 1

        count = min(
            result.get("b", 0),
            result.get("a", 0),
            result.get("l", 0) // 2,
            result.get("o", 0) // 2,
            result.get("n", 0)
        )

        return count
