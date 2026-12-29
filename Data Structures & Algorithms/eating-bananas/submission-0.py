import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #k range
        l,r = 1, max(piles)
        #set as max first
        res = r

        while l<=r:
            #mid
            k = l + (r-l)//2
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(float(p)/k)
            
            if totalTime <=h:
                res = k
                r = k-1
            else:
                l = k+1
        return res



