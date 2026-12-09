from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        bucket = [[] for i in range(len(nums))]
        for key, val in counter.items():
            bucket[val - 1].append(key)

        j = 0
        topKList = []
        for i in range(len(nums) - 1, -1, -1):
            numList = bucket[i]
            j += len(numList)
            topKList.extend(numList)
            if j >= k:
                break
        return topKList
        
        