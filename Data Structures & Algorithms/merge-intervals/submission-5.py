class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        buckets = [-1] * 1001

        for start, end in intervals:
            buckets[start] = max(buckets[start], end)

        res = []

        for start in range(1001):
            end = buckets[start]

            if end == -1:
                continue

            if res and start <= res[-1][1]:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])

        return res