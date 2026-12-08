class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.h=[float("-inf")]*k
        for x in nums: heapq.heappushpop(self.h,x)
        print(self.h)

    def add(self, val: int) -> int:
        heapq.heappushpop(self.h,val)
        return self.h[0]
    
