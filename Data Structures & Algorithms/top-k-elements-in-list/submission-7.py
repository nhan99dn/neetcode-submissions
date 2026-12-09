from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_counter = Counter(nums)
        tally_tracker = [list() for _ in range(len(nums))]
        for num, freq in num_counter.items():
            tally_tracker[freq - 1].append(num)
        n = len(nums)
        res = []
        while k > 0 and n > 0:
            if len(tally_tracker[n - 1]) > 0:
                res.extend(tally_tracker[n-1])
                k -= len(tally_tracker[n - 1])
            n -= 1
        return res

