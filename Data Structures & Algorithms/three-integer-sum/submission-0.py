class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # even this is a sliding window problem but here we need to make sure nums[i]!=nums[j]!=nums[k] and since we need to find 3 numbers equaling 0 we find the third using nums[k]= -nums[i]-nums[j] or nums[i]+nums[j]= nums[k] and when that condition satisfies we will add it to a list and that list is appended to the answer list. but be careful we are not working with a sorted list so we cannot move. we also need to keep track of duplicates and skip them and make sure we have i>0 because we dont want nums[0] and nums[-1] to be registered as a duplicate
        nums.sort()
        n=len(nums)
        answer:list[list[int]]=[]
        for i in range(n-2):
            # we want i to go till n-3 so that left= n-2 and right= n-1
            if nums[i]>0:
                break # if the smallest element is greater than 0 we cannot get 0 as the sum
            if i >0 and nums[i]==nums[i-1]:
                continue # we skip duplicates
            left= i+1
            right=n-1
            while left<right:

                total= nums[i]+nums[left]+nums[right]
                if total <0:
                    left=left+1
                elif total >0:
                    right=right-1
                else:
                    answer.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left]== nums[left-1]:
                    # handles duplicates from left
                        left=left+1
                    while left< right and nums[right]==nums[right+1]:
                    # handles duplicates from right
                        right=right-1
        
        return answer



        