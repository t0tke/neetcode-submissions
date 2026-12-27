class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x,y,z=target
        curx,cury,curz=0,0,0
        for triplet in triplets:
            a,b,c=triplet
            if (a==x or b==y or z==c) and max(a,curx)<=x and max(b,cury)<=y and max(c,curz)<=z:
                curx=max(a,curx)
                cury=max(b,cury)
                curz=max(c,curz)
        return curx==x and cury==y and curz==z
            