class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''the logic here is that after rotation atleast one side will still be sorted in increasing order so what we can do is we can check which side is that we find mid= (left+right)//2 and then if nums[mid] > nums[right] that means right side has the smallest element nums[mid] <= nums[right] then the mid can be the minium or the left side has the minimum. '''
        left=0
        right= len(nums)-1
        smallest= nums[0]
        while left<=right:
            mid= (left+right)//2
            smallest= min(nums[mid],smallest)
            if nums[mid]<nums[right]:
                # the min is either mid or in the left side
                right= mid-1
            else:
                # the min is in the right side
                left= mid+1
        
        return smallest


            
        