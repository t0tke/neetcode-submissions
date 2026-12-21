class Solution:
    def numDecodings(self, s: str) -> int:
        memo = [-1] * len(s)

        def dfs(i):
            if i == len(s): return 1
            if s[i] == '0': return 0

            if memo[i] != -1:
                return memo[i]

            one = dfs(i+1)
            two = dfs(i+2) if i+1<len(s) and int(s[i:i+2])<=26 else 0

            memo[i] = one + two
            return memo[i]

        return dfs(0)