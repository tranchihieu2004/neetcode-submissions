
class Solution:
    def decodeString(self, s: str) -> str:
        countStack = []
        stringStack = []

        currentString = ""
        k = 0

        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)

            elif char == '[':
                countStack.append(k)
                stringStack.append(currentString)

                currentString = ""
                k = 0

            elif char == ']':
                repeat = countStack.pop()
                previousString = stringStack.pop()

                currentString = previousString + currentString * repeat

            else:
                currentString += char

        return currentString
