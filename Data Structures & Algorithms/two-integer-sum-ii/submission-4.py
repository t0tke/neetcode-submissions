class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        diff=target-numbers[0]
        for i in range(len(numbers)):
            if numbers[i]>diff: break
            
        min=0
        max=len(numbers)-1


        while numbers[min]+numbers[max]!=target:
            if numbers[min]+numbers[max]>target: max-=1
            else: min+=1

        return [min+1,max+1]