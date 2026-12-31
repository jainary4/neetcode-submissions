class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        ''' the logic for this problem is to start from the left compute the sum at each point if the sum is negative we will move the left pointer so that ou prefix sum is not negative and then we select the max of max_sum or current sum'''
        max_sum=nums[0]
        curr_sum=0
        for n in nums:
            if curr_sum <0:
                curr_sum=0
            curr_sum+=n
            max_sum= max(max_sum,curr_sum)
        return max_sum

        