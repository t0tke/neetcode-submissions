class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lst=[[-1,-1] for _ in range(26)]
        ret=[]
        for i in range(len(s)):
            index=ord(s[i])-ord('a')
            if lst[index][0]==-1: lst[index][0]=i
            lst[index][1]=i

        lst.sort(key=lambda x: x[0])
        end,start=0,0
        for st in range(len(lst)):
            if lst[st][0]==-1: continue
            start=lst[st][0]
            end=lst[st][1]
            break

        for i in range(st+1,len(lst)):
            if lst[i][0]>end:
                ret.append(end-start+1)
                start = lst[i][0]
                end = lst[i][1]
            else:
                end=max(end,lst[i][1])
        ret.append(end-start+1)
        return ret