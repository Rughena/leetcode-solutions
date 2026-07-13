class Solution(object):
    def missingNumber(self, nums):
        new_nums = sorted(nums)
        n = len(nums)
        l = 0
        h = n-1
        while(l<=h):
            mid = (l+h)//2
            if new_nums[mid] == mid:
                l = mid+1
            else:
                h = mid-1
        return l