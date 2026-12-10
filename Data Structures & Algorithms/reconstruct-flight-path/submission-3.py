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
        edges = defaultdict(list)
        for [ori, dst] in tickets:
            edges[ori].append(dst)
        for adjList in edges.values():
            # sort in place O(V*ElogE) since we are doing sort for each vertices, assuming worst case that amoritzedly each vertice will have around E number edges
            adjList.sort(reverse=True)

        visited, res = set(), []
        def dfs(node):
            while edges[node]:
                next_dst = edges[node].pop()
                dfs(next_dst)
            res.append(node)
        dfs("JFK")
        return res[::-1]
