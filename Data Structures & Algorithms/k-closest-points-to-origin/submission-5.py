class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap=[]
        ret=[]
        for i in range(k):
            distance=(points[i][0])**2+(points[i][1])**2
            heapq.heappush(heap,(-distance,points[i]))
        for i in range(k,len(points)):
            distance=(points[i][0])**2+(points[i][1])**2
            heapq.heappushpop(heap,(-distance,points[i]))

        for x in heap:
            ret.append(x[1])
        return ret