class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''we need to normalise the string first and the. compare s[::-1] with the string s itself'''
        normalised= "".join(ch.lower() for ch in s if ch.isalnum())

        return normalised[::-1]==normalised
        