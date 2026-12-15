class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        ret=[]
        if len(digits)==0: return []

        def dfs(digits,k,lst):
            if len(lst)==len(digits):
                ret.append("".join(lst))
                return
            for i in range(len(mapping[digits[k]])):
                lst.append(mapping[digits[k]][i])
                dfs(digits,k+1,lst)
                lst.pop()
            return

        dfs(digits,0,[])
        return ret