class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        lst = deque(nums)
        res=[]
        def dfs(cur, left):
            if len(left)==0: res.append(cur.copy())
            for i in range(len(left)):
                newelem = left.popleft()
                cur.append(newelem)
                dfs(cur, left)
                cur.pop()
                left.append(newelem)
            return

        dfs([], lst)
        return res