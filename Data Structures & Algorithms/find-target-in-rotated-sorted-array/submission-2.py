class Solution:
    def search(self, nums: List[int], target: int) -> int:
        ''' we will use the same logic as the last problem but here we are finding a target so we need to find the sorted side and then ask if the target is in the range of that sorted half or not. '''
        left=0
        right= len(nums)-1
        while left<= right:
            mid= (left+right)//2
            if nums[mid]==target:
                return mid
            if nums[mid]<=nums[right]:
                if nums[mid]<target <= nums[right]:
                    # the target is in the right side and is in its range
                    left= mid+1
                else:
                    # is in the left side
                    right= mid-1
            else:
                if nums[mid] > target >= nums[left]:
                    right= mid-1
                else:
                    left= mid+1
        return -1

        