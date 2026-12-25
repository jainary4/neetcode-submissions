from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # a permutation of s1 and s2 is a substring with the same length and the same frequency of characters so the way to solve this is to use a frequency map. the way we will do it is by having a frequency map of s1 and then we will use sliding window for s2. we will start with left and then we will move to the right till the window right-left+1 is equal to the length of s1. map1==map2 if not we will reduce the current left index's element count value from the map2 and move left by one unit to the right and right by one we will again have a window of the same length as the length of s1 and we add the new element to the map2 and we will check again we will do this till right= length(s2)-1
        map1= Counter(s1)
        map2= Counter()
        left=0
        n=len(s1)
        for right, ch in enumerate(s2):
            
            map2[ch]= map2.get(ch,0)+1
            # when the length of the window is equal to the length of the first string we will check if the 2 maps are the same or not 
            if (right-left)+1==n:
                if map2==map1:
                    return True
                else:
                    # we will reduce the frequency of the current left character and move left by 1 
                    map2[s2[left]]= map2[s2[left]]-1
                    left= left+1
        return False

        
        