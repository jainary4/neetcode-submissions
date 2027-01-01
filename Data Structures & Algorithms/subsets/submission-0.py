class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]
        subset=[]
        def dfs(i:int):
            if i >=len(nums):
                result.append(subset[:])
                return
              # i is the index of the element of nums we are sending we need to take 2 decisions now either to add nums[i] in the subset or not 
            subset.append(nums[i])
            dfs(i+1)

            # and to not add it since we have added it above we will remove it and call the dfs algorithm on the next index 
            subset.pop()
            dfs(i+1)
        
        dfs(0)
        return result