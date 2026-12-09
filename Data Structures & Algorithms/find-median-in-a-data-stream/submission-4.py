from heapq import heappush, heappop
class MedianFinder:

    def __init__(self):
        self.lower, self.upper = [float('inf')], [float('inf')]

    def addNum(self, num: int) -> None:
        if len(self.lower) < len(self.upper):
            base = self.upper[0]
            # add to lower heap
            if base >= num:
                heappush(self.lower, -num)
            else:
                heappush(self.lower, -heappop(self.upper))
                heappush(self.upper, num)
        else:
            base = -self.lower[0]
            # add to upper heap
            if base <= num:
                heappush(self.upper, num)
            else:
                heappush(self.upper, -heappop(self.lower))
                heappush(self.lower, -num)


    def findMedian(self) -> float:
        if len(self.lower) == len(self.upper):
            return float(-self.lower[0]+self.upper[0])/2
        elif len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        else:
            return float(self.upper[0])
        
        