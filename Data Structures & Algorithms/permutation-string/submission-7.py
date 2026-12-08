class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        letter=dict()
        for char in s1:
            letter[char]=letter.get(char,0)+1
        for i in range(0,len(s2)-len(s1)+1):
            check=letter.copy()
            for j in range(i,i+len(s1)):
                if s2[j] not in check: break
                check[s2[j]]-=1
                if check[s2[j]]<0: break
            else: return True
            continue
        return False