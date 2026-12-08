class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k=k
        self.h=nums

    def add(self, val: int) -> int:
        heapq.heappush(self.h,val)
        ret=heapq.nlargest(self.k,self.h)
        return ret[-1]
    
