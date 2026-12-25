class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # this is a sliding window question as well but here the trick is to understand that area= (right-left)*min(heights[left],height[right]) if this is the max area we have seen till now we will record it in max if not then moving left or right will reduce the width we will only move in the direction where we saw the smaller height if it was left then we move left= left+1 if not right-1 
        m=0
        n= len(heights)
        left=0
        right=n-1
        while left<right:
            area= (right-left)*min(heights[left],heights[right])
            if area> m:
                m=area
            if heights[left]<heights[right]:
                left=left+1
            else:
                right=right-1

        return m 
        