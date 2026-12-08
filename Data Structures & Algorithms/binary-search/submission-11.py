class Solution:
    def search(self, nums: List[int], target: int) -> int:
            minn = 0
            maxx = len(nums) - 1
            while (minn <= maxx):
                i = (maxx + minn) // 2
                if nums[i] == target:
                    return i
                elif nums[i] > target:
                    maxx = i - 1
                else:
                    minn = i + 1
            return -1

