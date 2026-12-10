class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []

        def palindrom(s: str):
            i = 0
            j = len(s) - 1
            while i <= j:
                if s[i] != s[j]: return False
                i += 1
                j -= 1
            return True

        def dfs(i, cur):
            if cur and not palindrom(cur[-1]): return
            if i == len(s):
                res.append(cur.copy())
                return

            for j in range(len(s) - i):
                cur.append(s[i:i + j + 1])
                dfs(i + j + 1, cur)
                cur.pop()

        dfs(0, [])
        return res