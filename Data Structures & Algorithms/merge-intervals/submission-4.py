class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        lst=[]
        i=0
        while i<len(intervals):
            start,end=intervals[i]
            index=0
            for j in range(i+1,len(intervals)):
                if start <= intervals[j][0] <= end:
                    end = max(end,intervals[j][1])
                    index=j+1
                else: break
            if index==0: i+=1
            else: i=index
            lst.append([start,end])
        return lst