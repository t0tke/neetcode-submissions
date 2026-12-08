class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul_res = 1
        count_zer = 0
        index_zer = -31
        for i in range(len(nums)):
            if nums[i] != 0: mul_res *= nums[i]
            else:
                count_zer += 1
                index_zer = i
        if count_zer > 1: return [0] * len(nums)
        elif count_zer == 1:
            output = [0] * len(nums)
            output[index_zer] = mul_res
            return output
        else:
            output = [mul_res] * len(nums)
            for i in range(len(nums)):
                output[i] //= nums[i]
            return output



            