class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1 = len(word1)
        l2 = len(word2)
        result = []

        for i in range(max(l1,l2)):
            if i < l1:
                result.append(word1[i])
            if i < l2:
                result.append(word2[i])

        return ''.join(result)