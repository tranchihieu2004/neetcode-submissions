class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        n = len(people)
        l,r= 0, n -1
        result = 0
        while(l <= r):
            if (l == r):
                result += 1
                break
            if(people[l] + people[r] > limit):
                result += 1
                r -= 1
            else:
                result += 1
                l += 1
                r -= 1
        return result
