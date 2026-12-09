class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = r
        while l <= r:
            m = (l+r)//2
            # calculate total hours to finish files given rate m
            totalHr = 0
            for pile in piles:
                totalHr += math.ceil(float(pile)/m)
            if totalHr <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res
        
        
