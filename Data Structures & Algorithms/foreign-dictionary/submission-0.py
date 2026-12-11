"""
Model each letter as node, and edge from f -> t meaning f is lexicographically before t.
1. For each word, compute the edge based on string comparison:
2. togological sort the graph, return "" if there's cycle in the graph
"""
from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for w in words for c in w}
        indegrees={c: 0 for c in adj}
        
        for i in range(len(words)-1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))
            if w1[:minLen] == w2[:minLen] and len(w1) > len(w2):
                return ""
            for j in range(minLen):
                if w1[j] != w2[j]:
                    if w2[j] not in adj[w1[j]]:
                        adj[w1[j]].add(w2[j])
                        indegrees[w2[j]] += 1
                    break
        q = deque([c for c in indegrees if indegrees[c] == 0])
        res = []

        while q:
            char = q.popleft()
            res.append(char)
            for nei in adj[char]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)
        
        return "".join(res) if len(res) == len(indegrees) else ""