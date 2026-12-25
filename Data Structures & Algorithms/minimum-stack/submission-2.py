class MinStack:
    '''To solve this we will use 2 stacks one stack will handle all the push, pop operations the other stack will have the minimum element we will one push to it if an element pushed to the main stack is smaller than the smallest element in the min stack that way the min stack's top element is the smallest element and we can return that'''

    def __init__(self):
        self.stack:list[int]=[]
        self.min_stack:list[int]=[]
        

    def push(self, val: int) -> None:
        # when a new element comes in we add it to the main stack using this code 
        self.stack.append(val)
        # we also check if this new element if its smaller than the smallest element we have seen till now if the min stack is empty that means its the first element we will add it if not we will check if self.min_stack[-1] < val if not then we not add it if it is then we add it. 
        if not self.min_stack:
            self.min_stack.append(val)
        
        elif val <=self.min_stack[-1]:
            self.min_stack.append(val)
        

    def pop(self) -> None:
        if self.stack:
            element= self.stack.pop()
            if element== self.min_stack[-1] and self.min_stack:
                self.min_stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.min_stack[-1]
        
