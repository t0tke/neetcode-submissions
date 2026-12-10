class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res = []

        def palindrom(s: str):
            i = 0
            j = len(s) - 1

            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1

            return True

        def dfs(i, cur):
            if i == len(s):
                res.append(cur.copy())
                return

            for j in range(i, len(s)):
                substring = s[i:j+1]

                if palindrom(substring):
                    cur.append(substring)
                    dfs(j+1, cur)
                    cur.pop()

        dfs(0, [])
        return res