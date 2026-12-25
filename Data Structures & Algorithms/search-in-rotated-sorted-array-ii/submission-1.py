class Solution:
    def search(self, nums: List[int], target: int) -> bool:

        pivot = 0

        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                pivot = i
                break

        def binarySearch(l, r):
            while l <= r:
                mid = (l + r) // 2

                if nums[mid] == target:
                    return True
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1

            return False

        return binarySearch(0, pivot - 1) or binarySearch(pivot, len(nums) - 1)