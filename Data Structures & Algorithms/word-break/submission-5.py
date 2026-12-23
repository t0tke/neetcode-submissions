class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words=set(wordDict)
        max_len=0
        for x in wordDict:
            max_len=max(max_len,len(x))
        lst=[1]*len(s)
            
        def dfs(start):
            if start==len(s): return True
            if not lst[start]: return False

            for i in range(start, len(s)):
                if i-start>max_len: 
                    lst[start]=0
                    return False
                elif s[start:i+1] in words:
                    if dfs(i+1): return True
            lst[start]=0
            return False
        return dfs(0)