class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap=[]
        ret=[]
        for p in points:
            distance=math.sqrt((p[0])**2+(p[1])**2)
            heap.append((-distance,p))
        heapq.heapify(heap)
        for i in range(len(points)-k):
            heapq.heappop(heap)
        for x in heap:
            ret.append(x[1])
        return ret