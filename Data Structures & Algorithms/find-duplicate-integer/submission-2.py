class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = 0

        # 1. Pronalaženje mesta susreta unutar ciklusa
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # 2. Pronalaženje početka ciklusa
        slow = 0

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow