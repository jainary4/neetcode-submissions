class Solution:
    def isValid(self, s: str) -> bool:
        '''the idea behind this problem is to traverse the list and add it to a stack or a dict with the opening and closing brackets as key and value pairs. the idea is that an opening bracket needs to be closed first before an inner bracket can be closed. '''

        pair= { ")" : "(", "}":"{","]": "[" }
        stack: list[str]=[]
        for ch in s :
            if ch in pair:
                if stack:
                    bracket=stack.pop()
                    if bracket!=pair[ch]:
                        return False
                else:
                    return False
                
            else:
                stack.append(ch)
        
        return not stack