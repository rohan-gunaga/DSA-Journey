class Solution(object):
    def arrayPairSum(self, nums):

        nums.sort()

        selected = nums[0:len(nums):2]
        
        return sum(selected)









        
        