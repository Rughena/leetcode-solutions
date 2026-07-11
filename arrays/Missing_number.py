class Solution(object):
    def missingNumber(self, nums):
        new_nums = sorted(nums)
        n = len(nums)
        l = 0
        h = n-1
        while(l<=h):
            mid_value = (l+h)//2
            if new_nums[mid_value] == mid_value:
                l = mid_value+1
            elif mid_value < new_nums[mid_value]:
                h = mid_value-1
            else:
                l = mid_value+1
        return l