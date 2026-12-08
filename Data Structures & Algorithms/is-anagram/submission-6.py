class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        d=dict()
        for x in s:
            if x not in d:
                d[x]=1
            else: d[x]+=1
        print(d)
        for x in t:
            if x not in d:
                return False
            else:
                d[x]-=1
                if d[x]<0: return False
        return True
        