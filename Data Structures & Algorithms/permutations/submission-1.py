class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        lst = deque(nums)
        res=[]
        def dfs(cur, left):
            if len(left)==0: res.append(cur)
            for i in range(len(left)):
                arr = cur.copy()
                newelem = left.popleft()
                arr.append(newelem)
                dfs(arr, left)
                left.append(newelem)
            return

        dfs([], lst)
        return res