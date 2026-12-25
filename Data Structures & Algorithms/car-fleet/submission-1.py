class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ''' the idea for this this question is to understand that the car that is ahead of another car can never be overtaken we can only reach the car and match the speed so we need to compare the cars which are the top of the position with the others and the stack will save the time of arrival of the position leader. if we can find a time for another car that is less than or equal to the position leader then that car will be in the same fleet as the leader and the stack will store the different fleets based on their time of arrival.'''
        cars= sorted(zip(position,speed), reverse=True)
        stack:list[float]=[]# will save the time of arrival if there is a new time we add it to the stack will compare the others with this time as the cars ares sorted in decreasing position and so a car can at best only catch up to the car just ahead of it and not overtake. 
        for pos,s in cars:
            time= (target-pos)/s
            if not stack or time > stack[-1]:
                stack.append(time)
        
        return len(stack)
            
        