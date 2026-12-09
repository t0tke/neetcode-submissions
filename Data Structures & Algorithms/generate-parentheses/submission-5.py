class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def dfs(left,right,cur):
            if left==right==0: 
                res.append("".join(cur))
                return
            
            if left>0:
                cur.append("(")
                dfs(left-1,right,cur)
                cur.pop()
            if left<right and right>0:
                cur.append(")")
                dfs(left,right-1,cur)
                cur.pop()
            
            return
        
        dfs(n-1,n,["("])
        return res