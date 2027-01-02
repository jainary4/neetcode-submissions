class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits)==0:
            return []
        phone_map = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz",
        }
        result:list[str]=[]
        path:list[str]=[]
        def dfs(index:int):
            if index== len(digits):
                result.append("".join(path))
                return result
            
            for ch in phone_map[digits[index]]:
                path.append(ch)
                dfs(index+1)
                path.pop()
        
        dfs(0)
        return result
