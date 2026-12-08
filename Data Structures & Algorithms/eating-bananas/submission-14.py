class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left <= right:
            mid = (right + left) // 2

            hours = 0

            for x in piles:
                hours += (x + mid - 1) // mid

                if hours > h:
                    break

            if hours > h:
                left = mid + 1
            else:
                right = mid - 1

        return left