class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        '''the logic here is a decision tree the decision we make is to add an element or not to the sub array once we decide to not inlcude that element we never use it so that we dont get repeats. and at eah point we keep track of the sum '''
        result=[]
        def dfs(index:int,curr:list[int],total:int):
            if total==target:
                result.append(curr[:])
                return
            
            if index >=len(nums):
                return 
            
            if total > target:
                return
            
            # now the 2 decision we make one is to add the current candidate element the other is to not
            curr.append(nums[index])
            dfs(index,curr,total+nums[index]) # if the element is choosen it can be added again so we send in the same index

            # if we dont choose to add it then we can never choose it again so we move the index 
            curr.pop()
            dfs(index+1,curr,total)
        
        dfs(0,[],0)
        return result
        