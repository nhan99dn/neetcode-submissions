class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        #sort on start, and then end
        intervals.sort(key=lambda x: (x[0], [1]))
        ans, minHeap, i = {}, [], 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(minHeap, (r-l+1, r))
                i += 1
            
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)
            ans[q] = minHeap[0][0] if minHeap else -1
        return [ans[q] for q in queries]
                

