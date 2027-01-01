class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        answer=[]
        if len(nums)==1:
            return [nums[:]] # base case
        
        # now we will walk down the decision tree 
        for i in range(len(nums)):
            n= nums.pop(0)
            result= self.permute(nums) # this will give me a list of lists in the first call i get [2,3] and [3,2] now we need to add back the one and then add the first element popped from nums back and append the result
            for l in result:
                l.append(n)
            nums.append(n)
            answer.extend(result)
        
        return answer
        