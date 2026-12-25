class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we will use the complement and use a map to find if the complement exists in the map or not if the complement is in the map then we return its index and we return the list
        m= {}
        for i,num in enumerate(nums):
            complement=target-num
            if complement in m:
                return [m[complement],i]
            else:
                m[num]=i
        
        