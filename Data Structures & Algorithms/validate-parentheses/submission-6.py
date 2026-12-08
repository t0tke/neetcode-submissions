class Solution:
    def isValid(self, s: str) -> bool:
        bracketsOpening={"[":"]","(":")","{":"}"}
        bracketsClosing = {"]": "[", ")": "(", "}": "{"}
        if len(s) % 2 != 0: return False
        stack=[]

        for i in range(len(s)):
            if s[i] in bracketsOpening:
                stack.append(s[i])
            else:
                if not bool(stack): return False
                if stack.pop()!=bracketsClosing[s[i]]: return False

        if len(stack)==0: return True
        else: return False 