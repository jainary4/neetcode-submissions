class Solution:
    def jump(self, nums: List[int]) -> int:
        '''the logic is to traverse the nums array at each point we we check whats the furthest we can go '''
        jumps=0
        r=0
        l=0
         # target condition we want to reach end of the array
        while r < len(nums)-1:
            furthest=0
            for i in range(l,r+1):
                furthest= max(furthest,i+nums[i])
            l=r+1
            r=furthest
            jumps=jumps+1
        return jumps
        
        