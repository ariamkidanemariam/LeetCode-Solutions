class Solution(object):
    def containsDuplicate(self, nums):
        count_nums = {}
        for arr in nums:
            if arr in count_nums:
                return True
            else:
                count_nums[arr] = 1
        return False
