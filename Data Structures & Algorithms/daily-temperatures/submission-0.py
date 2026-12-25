class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ''' the way we solve it is by keeping a stack that stores the indicies of warmer days so the coldest days are in the bottom and the warmer ones are on the top when a new temp comes in we check if its warmer than the top element in the stack if it is we pop the top element we get its index and the current index to resolve the days after ith day for warmer temperature and we append it to the result array that is initialised to be 0 and we do this till the stack is non empty and we have top elements that are colder than the given day and then we add the current day into the stack'''
        result= [0]*len(temperatures)
        stack=[]
        for i,temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                index= stack.pop()
                result[index]=i-index # index is the index of the element that was the warmer temperature earlier and i is the idnex of the current warmer temp so we update the older result index with the difference of the current warmer day and the older one 
            stack.append(i)
        
        return result
        