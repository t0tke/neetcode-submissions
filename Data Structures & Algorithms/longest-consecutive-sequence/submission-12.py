class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        checked = set()
        cs = dict()
        maxx = 1 if nums else 0
        for x in nums:
            if x in checked: continue
            checked.add(x)
            count = 1
            next = x + 1

            while next in s:
                if next in cs:
                    count += cs[next]
                    break
                else:
                    count += 1
                    checked.add(next)
                    next += 1

            cs[x] = count
            if maxx < count:
                maxx = count

        return maxx