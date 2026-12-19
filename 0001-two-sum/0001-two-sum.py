class Solution(object):
    def twoSum(self, nums, target):
        seen={}
        for i in range(len(nums)):
            y = target - nums[i]
            if y in seen:
                return [i, seen[y]]
            else:
                seen[nums[i]]=i


        