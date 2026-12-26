
class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        def check(mid):
            count = 1
            total = 0

            for x in nums:
                if total + x > mid:
                    count += 1
                    total = x
                else:
                    total += x

            return count <= k

        left = max(nums)
        right = sum(nums)

        while left < right:
            mid = (left + right) // 2

            if check(mid):
                right = mid
            else:
                left = mid + 1

        return left
