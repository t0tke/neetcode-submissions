class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            y = abs(heapq.heappop(heap))
            x = abs(heapq.heappop(heap))
            if x < y:
                heapq.heappush(heap,x - y)

        if heap: return abs(heapq.heappop(heap))
        else: return 0