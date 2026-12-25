class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # we solve this using 2 pointers one is left at 0 and the other is len(numbers)-1 since the array is sorted if the target < total left=left+1 and total > target : right= right-1
        right, left= len(numbers)-1,0
        while left < right:
            total= numbers[left]+numbers[right]
            if total==target:
                return [left+1,right+1]
            if total> target:
                right=right-1
            if total < target:
                left= left+1
        
        return []

