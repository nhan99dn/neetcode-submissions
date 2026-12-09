from heapq import heappush, heappop
class Solution:
    def distance(self,x, y):
        return math.sqrt(x**2 + y**2)
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        for point in points:
            d = self.distance(point[0], point[1])
            heappush(minHeap, (d, point))
        res = []
        while k > 0:
            res.append(heappop(minHeap)[1])
            k -= 1
        return res
                