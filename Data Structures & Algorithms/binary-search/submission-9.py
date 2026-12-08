class Solution:
    def search(self, nums: List[int], target: int) -> int:
            minn = 0
            maxx = len(nums) - 1
            while (minn != maxx):
                i = int((maxx + minn) / 2)
                if nums[i] == target:
                    return i
                elif nums[i] > target:
                    maxx = i - 1
                    if maxx<0: return -1
                else:
                    minn = i + 1
                    if minn>len(nums)-1: return -1
            if nums[maxx] == target:
                return maxx
            else:
                return -1

