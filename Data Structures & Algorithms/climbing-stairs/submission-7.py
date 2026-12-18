class Solution:
    def climbStairs(self, n: int) -> int:
        num_two = 0
        num_one = n
        count = 0
        while num_one >= 0:
            count += math.factorial(num_two+num_one)/(math.factorial(num_one)*math.factorial(num_two))
            num_two += 1
            num_one -=2
        return int(count)