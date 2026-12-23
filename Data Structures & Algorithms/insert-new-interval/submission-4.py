class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        lst=[]
        insert=-1
        start=newInterval[0]
        end=newInterval[1]
        for i in range(len(intervals)):
            if intervals[i][0]>end:
                lst.append(intervals[i])
                continue
            if start>intervals[i][1]:
                insert=i
                lst.append(intervals[i])
                continue

            start=min(start,intervals[i][0])
            end=max(end,intervals[i][1])
        if insert == -1:
            lst.insert(0,[start,end])
        else:
            lst.insert(insert + 1, [start, end])
        return lst