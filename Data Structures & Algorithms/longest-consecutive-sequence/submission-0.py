class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # we solve this using a set we populate the nums in a set 
        # the logic is we want to compute the length of the sequence if its greater than the longest we have seen so far we update longest with the length. and we will loop till each num in nums for each num we will check if num-1 is in the set or not if its not that means this number is a possible head to a sequence if num-1 is in the set we skip because we want to start from the head and then update length till current+1 is in the set
        s= set(nums)
        longest= 0
        for num in nums:
            if num-1 in s:
                continue
            else:
                current= num 
                length =1
                while current+1 in s:
                    length+=1
                    current+=1
            if length>longest:
                longest= length
        
        return longest
        