class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_products = [1]*len(nums)
        for i in range(1,len(nums)):
            left_products[i] = nums[i-1] * left_products[i-1]

        right_products = [1]*len(nums)
        for i in range(len(nums)-2, -1, -1):
            right_products[i] = nums[i+1] * right_products[i + 1]

        output = []
        for i in range(len(nums)):
            output.append(left_products[i] * right_products[i])
        return output



            