class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.h = nums[:k]

        if len(self.h) < k:
            self.h.extend([float("-inf")] * (k - len(self.h)))

        heapq.heapify(self.h)

        for i in range(k, len(nums)):
            heapq.heappushpop(self.h, nums[i])

    def add(self, val: int) -> int:
        heapq.heappushpop(self.h, val)
        return self.h[0]