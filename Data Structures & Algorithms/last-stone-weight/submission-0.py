from heapq import heapify, heappush, heappop
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-1 * stone for stone in stones]
        heapify(maxHeap)
        while len(maxHeap) >= 2:
            s1, s2 = heappop(maxHeap), heappop(maxHeap)
            if s1 != s2:
                heappush(maxHeap, s1 - s2)
        return -1 * maxHeap[0] if len(maxHeap) > 0 else 0