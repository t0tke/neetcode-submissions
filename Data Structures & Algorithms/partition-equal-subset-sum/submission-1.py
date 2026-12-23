class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False

        target = total // 2
        visited = set()

        def dfs(i, cur):
            if cur == target:
                return True

            if i == len(nums) or cur > target:
                return False

            if (i, cur) in visited:
                return False

            visited.add((i, cur))

            return (
                dfs(i + 1, cur + nums[i]) or
                dfs(i + 1, cur)
            )

        return dfs(0, 0)