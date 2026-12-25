class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''we will solve this using prefix products output[i]= prefix[i]*suffix[i] we can solve this by keeping track of both prefix and suffix and we will omit self by first updating output[i] with prefix and then updating prefix and sufix*= nums[i]'''
        n= len(nums)
        output= [1]*n
        prefix=1
        for i in range(n):
            output[i]*=prefix
            prefix*=nums[i]
        
        suffix= 1
        # now we need to go from last element to the first
        for i in range(n-1,-1,-1):
            output[i]*= suffix
            suffix*=nums[i]
        
        return output
        