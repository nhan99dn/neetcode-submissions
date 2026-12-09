class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        target_number_to_index = dict()
        for i, num in enumerate(nums):
            if num in target_number_to_index:
                return [target_number_to_index[num], i]
            target_number_to_index[target - num] = i
        return [0,0]
        