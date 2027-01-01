class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        '''the logic here is to understand that the sum of gas must be greater than or equal to the sum of cost or else its impossible to complete a circular trip. '''
        if sum(gas) < sum(cost):
            return -1
        
        # now if the sum of gas is not less than cost we need to find the difference and use a greedy algorithm where if the total which is the difference of the gas[i]-cost[i] that we will add at each step is negative we will re assign total to 0 and will move i to i+1 the logic is that if total is less than zero that means we cannot start from that point and the answer is to start from another index.
        total=0
        result=0
        for i in range(len(gas)):
            difference= gas[i]-cost[i]
            total+=difference
            if total <0:
                total=0
                result=i+1

        return result
            
           
            
        
        return i