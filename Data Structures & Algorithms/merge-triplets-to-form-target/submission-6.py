class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = target
        curx, cury, curz = 0, 0, 0

        for a, b, c in triplets:
            if a <= x and b <= y and c <= z:
                curx = max(a, curx)
                cury = max(b, cury)
                curz = max(c, curz)

        return curx == x and cury == y and curz == z