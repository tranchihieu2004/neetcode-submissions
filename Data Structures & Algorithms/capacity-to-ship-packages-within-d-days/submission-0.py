class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)

        while l <= r:
            mid = (l + r) // 2

            days_needed = 1
            current_weight = 0

            for w in weights:
                if current_weight + w > mid:
                    days_needed += 1
                    current_weight = 0

                current_weight += w

            if days_needed <= days:
                r = mid - 1
            else:
                l = mid + 1

        return l