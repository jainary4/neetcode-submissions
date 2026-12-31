class Solution:
    def canJump(self, nums: List[int]) -> bool:
        target= len(nums)-1
        max_jump=0
        for i,jump in enumerate(nums):
            if i>max_jump:
                return False # we are at an index that cannot be reached by taking the jumps
            max_jump= max(max_jump,i+jump)
            if max_jump>=target:
                return True
        
        return True
        