class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k=k
        self.h=[-x for x in nums]
        heapq.heapify(self.h)

    def add(self, val: int) -> int:
        heapq.heappush(self.h,-val)
        x=[]
        for i in range(self.k):
            x.append(heapq.heappop(self.h))
        ret=-x[-1]
        for elem in x:
            heapq.heappush(self.h,elem)
        return ret
    
