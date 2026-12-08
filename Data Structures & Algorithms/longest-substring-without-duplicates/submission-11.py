class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = dict()
        left = 0
        maxx = 0

        for i in range(len(s)):
            if s[i] in seen:
                left = max(left, seen[s[i]] + 1)

            seen[s[i]] = i

            length = i - left + 1
            maxx = max(maxx, length)

        return maxx