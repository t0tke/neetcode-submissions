class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {"]": "[", ")": "(", "}": "{"}
        if len(s) % 2 != 0: return False
        stack=[]

        for i in range(len(s)):
            if s[i] not in brackets:
                stack.append(s[i])
            else:
                if not stack: return False
                if stack.pop()!=brackets[s[i]]: return False

        return not stack