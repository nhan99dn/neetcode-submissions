"""
1. construct adjacency list
2. Doing dfs with start of the jfk, as we goes, we sort the adj list of current node, and then dfs based on the lexicographically order.

Problem is we can not mark the node as visited, because it is possible that we come back to the node again due to another return flight.

What if we keep track of the visited flight path instead of node ?

meaning if we already traverse through the path A -> B, later on traverse back to B -> A through return flight, we add both to the visited to make sure that we do not travese through the path again, since each ticket will be exactly once, we do not worry about multiple flight from A -> B or B -> A
"""
from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for src, dst in sorted(tickets)[::-1]:
            adj[src].append(dst)

        res = []
        def dfs(src):
            while adj[src]:
                dst=adj[src].pop()
                dfs(dst)
            res.append(src)
        dfs('JFK')
        return res[::-1]