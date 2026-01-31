class Solution(object):
    def minimumPrefixLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = len(nums) - 1
        while nums[i] > nums[i - 1] and i > 0:
            i -= 1
        
        return i