from collections import defaultdict
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        edges = defaultdict(list)
        for u, v, w in flights:
            edges[u].append((v, w))
        
        res = [float('inf')] * n
        res[src] = 0
        q = deque([(0, src, 0)])  # (stops, current_city, current_cost)
        
        while q:
            stops, cur, cost = q.popleft()
            if stops > k:
                continue
            for nei, w in edges[cur]:
                if cost + w < res[nei]:
                    res[nei] = cost + w
                    q.append((stops + 1, nei, cost + w))
                    
        return res[dst] if res[dst] != float('inf') else -1
