class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        n, m = len(word), len(abbr)
        i, j = 0, 0
        while i < n and j < m:
            if abbr[j] == '0':
                return False
            elif abbr[j] == word[i]:
                i += 1
                j += 1
            elif abbr[j].isalpha(): 
                return False
            else:
                shift = 0
                while j < m and abbr[j].isdigit(): 
                    shift = shift * 10 + int(abbr[j]) 
                    j += 1
                i += shift
        return (i == n) and (j == m)