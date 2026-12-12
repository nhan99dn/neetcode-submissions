"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

"""
1. sort the intervals base on start time and end time (meaning if start time equals, compares by end time)
2. we keep minHeap, keep track of the endTime for each meeting
"""
from heapq import heappush, heappop
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: (x.start, x.end))
        res, h = 0, []
        for interval in intervals:
            start, end = interval.start, interval.end
            # if queue is empty or the current lowest end time is greater than start time, we add to queue
            if h and h[0] <= start:
                heappop(h)
            heappush(h, end)
            res = max(res, len(h))
        return res

        