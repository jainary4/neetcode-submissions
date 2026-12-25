class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ''' we solve this using the same logic is the max non repeating sub string except here we can replace upto k characters so we will use a hash map to record the frequency of the characters we add so that we can find the max_freq and we can update_max_length as we move the window from the right we only shrink if right-left+1 - max_freq > k meaning there are move elements that need to be replaced than k then we need to shrink from the left and move left one unit to the right and at the end we return max_length which is the max of max_freq or right-left+1'''
        freq= {}
        max_length=0
        max_freq=0
        left=0
        for right,ch in enumerate(s):
            freq[ch]= freq.get(ch,0)+1
            max_freq= max(max_freq, freq[ch])
            while (right-left+1)-max_freq >k:
                freq[s[left]]= freq[s[left]]-1 # we dont use get here because we dont want to set a default value
                left=left+1
        max_length= max(max_length, right-left+1)
        return max_length

        