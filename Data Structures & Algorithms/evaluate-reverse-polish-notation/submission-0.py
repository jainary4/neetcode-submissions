class Solution:
    def operation(self,a:int, b:int, token:str)-> int:
        if token=="+":
            return a+b
        elif token=="-":
            return a-b
        elif token=="*":
            return a*b
        else:
            return int(a/b)

    def evalRPN(self, tokens: List[str]) -> int:
        '''the way to this problem is to read the list from left to right. if the char is an operand {+,/,*,-} then we pop the last 2 elements from the stack we compute the operation say this is the read of the first 3 elements 1,2,+ so we add 2+1 and we add the result to the stack and we continue. if the character is not a operator we convert the char to an int because that is a number and add it to a stack. at the end the stack will only have one element left which is the result we return. we are assuming at every point there is no error in the calculation order meaning the stack will have 2 elements we can pop from and a valid operand. '''
            
        operator= {"+","-","/","*"}
        stack:list[int]=[]
        for token in tokens:
            if token in operator:
                # we need to pop the top 2 and perform the operation
                b= stack.pop()
                a= stack.pop()
                result= self.operation(a,b,token)
                stack.append(result)
            
            else:
                stack.append(int(token))
        
        return stack[-1]
        