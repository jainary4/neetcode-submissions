class Solution:
    def search(self, nums: List[int], target: int) -> int:
        ''' the algorithm is to start at the middle eliminate half the list and then do it again till left<=right'''
        left=0
        right= len(nums)-1
        while left<= right:
            mid= (left+right)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]> target:
                right= mid-1
            else:
             left= left+1
        return -1
        