class Solution:
    def climbStairs(self, n: int) -> int:
        '''we can solve it using a bottom up array that keeps a track of number of ways to get to nth step. the number of ways to get to step 1 is 1 and for step 2 its 2. Step 3 can be reached from step 1 and step 2 so if we continue from step 1 we can reach step 3 in 2 ways 1->3 , 1->2->3 and from step 2 there is 2 ways 1->2->3 and 0->2->3 so way to get to step n is given by ways(n-1)+ways(n-2)'''
        ways=[0]*n
        if n==1:
            return 1
        
        if n==2:
            return 2
        ways[0]=1
        ways[1]=2
        for i in range(2,n):
            ways[i]= ways[i-1]+ways[i-2]
        
        return ways[n-1]
        