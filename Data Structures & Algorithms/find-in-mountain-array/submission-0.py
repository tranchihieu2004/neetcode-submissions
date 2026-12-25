class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        cache = {}

        def get(i):
            if i not in cache:
                cache[i] = mountainArr.get(i)
            return cache[i]

        # Step 1: Find Peak
        l, r = 0, mountainArr.length() - 1

        while l < r:
            mid = (l + r) // 2

            if get(mid) < get(mid + 1):
                l = mid + 1
            else:
                r = mid

        peak = l

        # Step 2: Search ascending part
        l, r = 0, peak

        while l <= r:
            mid = (l + r) // 2

            if get(mid) == target:
                return mid
            elif get(mid) < target:
                l = mid + 1
            else:
                r = mid - 1

        # Step 3: Search descending part
        l, r = peak + 1, mountainArr.length() - 1

        while l <= r:
            mid = (l + r) // 2

            if get(mid) == target:
                return mid
            elif get(mid) < target:
                r = mid - 1
            else:
                l = mid + 1

        return -1