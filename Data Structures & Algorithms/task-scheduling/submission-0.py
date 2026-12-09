from collections import Counter
from heapq import heapify, heappush, heappop
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        tally = Counter(tasks)
        maxHeap = [-count for count in tally.values()]
        heapify(maxHeap)
        
        time = 0
        q = deque() # [(remaining, time stamp)]
        while maxHeap or q:
            time += 1
            if maxHeap:
                c = 1 + heappop(maxHeap)
                if c:
                    q.append((c, time + n))
            else:
                time = q[0][1]
            
            if q and q[0][1] == time:
                heappush(maxHeap, q.popleft()[0])
        return time
                
