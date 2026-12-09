class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = set()
        for i in range(len(nums) - 2):
            j, k = i + 1, len(nums) - 1
            while j < k:
                twoSum = nums[j] + nums[k]
                target = -1 * nums[i]
                if twoSum == target:
                    # avoid duplicate triplets
                    answer.add((nums[i], nums[j], nums[k]))
                    
                if twoSum >= target:
                    k -= 1
                else:
                    j += 1
        print(answer)
        return [list(item) for item in answer]
                