class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)-1
        mid= l + (r-l)//2
        while mid > l:
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid
            else:
                l = mid
            mid = l + (r-l)//2
        #check on next item also
        if mid + 1 < len(nums) and nums[mid+1] == target:
            return mid + 1
        if nums[mid] == target:
            return mid
        return -1