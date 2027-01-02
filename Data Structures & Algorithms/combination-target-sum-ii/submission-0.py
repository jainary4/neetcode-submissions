class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result=[]
        candidates.sort()
        def dfs(index,curr,target):
            if target==0:
                result.append(curr[:])
                return
            
            if target<0:
                return
            
            if index >=len(candidates):
                return 

            prev=-1
            for i in range(index,len(candidates)):
                if candidates[i]==prev:
                    continue # we dont want to use the same element again 

                curr.append(candidates[i])
                dfs(i+1,curr,target-candidates[i])
                curr.pop()
                prev=candidates[i]
        
        dfs(0,[],target)
        return result

    
        