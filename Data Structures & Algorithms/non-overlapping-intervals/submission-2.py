class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        lst=[]
        delete=set()
        i=0
        while i<len(intervals):
            start,end=intervals[i]
            index=i+1
            for j in range(i+1,len(intervals)):
                if start<=intervals[j][0]<end:
                    if intervals[j][1]>end:
                        delete.add(j)
                        index+=1
                    else:
                        delete.add(i)
                        break
                else:
                    break
            i=index
        return len(delete)