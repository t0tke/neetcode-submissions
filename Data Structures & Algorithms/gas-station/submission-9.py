class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start=0
        visited=0
        while start<len(gas):
            gasL=0
            if visited>len(gas): return -1
            visited+=1
            for step in range(len(gas)):
                i=(start+step)%len(gas)
                gasL+=gas[i]
                if gasL>=cost[i]:
                    visited+=1
                    gasL-=cost[i]
                else:
                    start=(i+1)%len(gas)
                    break
            else:
                return start