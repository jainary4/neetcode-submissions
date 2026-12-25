class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ''' we can solve this using a sliding window and a set what we can do is set left to 0 and right will move and at each point we will check if the char is in the set or not if its not we will add it to the set and will keep moving if the element is already in the set we will remove elements from the set till s[right] is not in the set and will update left by one we are basically moving left till the slice s[left:right+1] has unique element and every time we add to the set we will update max_length by right-left+1'''
        seen=set()
        max_length=0
        left=0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left=left+1
            if s[right] not in seen:
                seen.add(s[right])
                max_length= max(max_length,right-left+1)
        
        return max_length
        