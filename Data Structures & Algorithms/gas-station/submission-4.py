class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start=0
        visited=set()
        while start<len(gas):
            gasL=0
            if start in visited: return -1
            visited.add(start)
            for step in range(len(gas)):
                i=(start+step)%len(gas)
                visited.add(i)
                gasL+=gas[i]
                if gasL>=cost[i]:
                    gasL-=cost[i]
                else:
                    start=(i+1)%len(gas)
                    break
            else:
                return start