class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        t=[]
        for x in s:
            if x.isalnum():
                t.append(x)

        for i in range(len(t)//2):
            if t[i] != t[len(t)-1-i]: return False

        return True