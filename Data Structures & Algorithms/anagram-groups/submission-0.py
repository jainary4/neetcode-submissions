class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''we can solve this by using normalisation. we know each string is lower    case what we want to do is we want to find a key for each anagram group and the key will be the alphebatically sorted string so the key for act , cat is act so we will save {"act":["act","cat"]} for every string we will normalise it and then we will see if that key is in the dict or not if it is we will add the original string to its value list if not we will add the key with an empty list. this gives the normalised string "".join(sorted(s))'''
        m: dict[str,list[str]]= {}
        answer=[]
        for s in strs:
            normalised= "".join(sorted(s))
            if normalised in m:
                m[normalised].append(s)
            else:
                m[normalised]=[s]
        
        for key, value in m.items():
            answer.append(value)
        
        return answer
        


        