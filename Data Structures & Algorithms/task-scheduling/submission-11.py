class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counter = [0] * 26
        heap = []
        for x in tasks:
            counter[ord(x) - ord("A")] += 1
        for i in range(len(counter)):
            if counter[i] > 0:
                heap.append(-counter[i])
        heapq.heapify(heap)

        q = deque()
        count = 0
        while heap or q:
            if q and q[0][1] == count:
                heapq.heappush(heap, q[0][0])
                q.popleft()
            if heap:
                x = heapq.heappop(heap)
                if x+1<0: q.append((x+1, count + n + 1))
                count+=1
            else:
                count=q[0][1]
        return count