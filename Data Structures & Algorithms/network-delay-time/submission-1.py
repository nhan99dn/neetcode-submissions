"""
Records edges list and its time(cost) in tuple format

do dfs starting at k, record the time as we goes, as we do dfs, we keep track of the cost by adding to the edge *time
during dfs we capture the minimum time it takes to reach current node

"""
from collections import defaultdict
from heapq import heappush, heappop
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for [u, v, t] in times:
            edges[u].append((v,t))
        
        heap = [(0, k)]
        visited = set()
        res = 0
        while heap:
            time, node = heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            res = max(res, time)
            for v,t in edges[node]:
                if v not in visited:
                    heappush(heap, (time + t, v))
        return res if len(visited) == n else -1