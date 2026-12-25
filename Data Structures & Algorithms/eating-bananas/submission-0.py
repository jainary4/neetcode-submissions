class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''the logic here is that we if k is the speed that lets koko eat the piles in <=h hours then (k+1),(k+2)... will also let koko eat the piles in <=h hours. if k is the speed that lets koko eat the piles in >h the same is true for k-1, k-2... and the mininum speed k=1 and the max will be the max of the piles array because raising more than that gives us nothing as koko will wait for the next hour to eat the next pile. so 1<=k <= max(piles) and for each k we can find a bool true or false that will tell us if that value of k gives us the piles eaten in <=h we can find that using this (p+k-1)//k gives us the time in hrs to eat a pile with p items at a speed of k per hr. sum((p+k-1) for p in piles ) gives me the total we check if the total <=h if it is then we will look for a smaller pile if not we will look for a larger k so the binary seach we are doing is on the possible values of k '''
        left=1
        right= max(piles)
        ans= right
        while left<=right:
            mid= (left+right)//2
            # mid is our k value we will test for this value of k 
            time=0
            for p in piles:
                time+= (mid+p-1)//mid
                
            if time <= h:
                # this means we can look for smaller values
                ans= mid
                right = mid-1
            else:
                # it takes more time to eat the pile so we need to look for a higher k
                left= mid+1
        
        return ans
        