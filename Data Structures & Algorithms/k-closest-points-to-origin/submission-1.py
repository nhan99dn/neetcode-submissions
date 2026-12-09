from heapq import heappush, heappop
class Solution:
    def distance(self,x, y):
        return math.sqrt(x**2 + y**2)
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        order = [(self.distance(point[0], point[1]), point) for point in points]
        order.sort(key=lambda x: x[0])
        return [order[i][1] for i in range(k)]
                