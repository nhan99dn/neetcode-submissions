"""
choose 

"""
from collections import defaultdict
from heapq import heappush, heappop
class Solution:
    def cost(self, xi, yi, xj, yj):
        return abs(xi - xj) + abs(yi - yj)
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # construct edges, keep track edge from A -> [(node, cost)]
        edges = defaultdict(list)
        for i, pointA in enumerate(points):
            for j, pointB in enumerate(points):
                if i != j:
                    edges[i].append((j, self.cost(pointA[0], pointA[1], pointB[0], pointB[1])))
        
        # prims algorithm, start at the first index
        res, visit, frontiers = 0, set(), [(0, 0)]
        while len(visit) < len(points) and frontiers:
            cost, cur = heappop(frontiers)
            if cur in visit:
                continue
            res += cost
            visit.add(cur)
            for neiIdx, weight in edges[cur]:
                if neiIdx not in visit:
                    heappush(frontiers, (weight, neiIdx))
        return res




