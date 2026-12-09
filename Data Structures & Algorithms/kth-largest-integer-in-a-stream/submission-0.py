from heapq import heappush, heappop
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.h = []
        self.k = k
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        # able to add to heap
        if len(self.h) < self.k:
            heappush(self.h, val)
        else:
            if val > self.h[0]:
                heappop(self.h)
                heappush(self.h, val)
        return self.h[0]
