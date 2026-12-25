class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # we solve this using sliding window the logic is to have a max_gain variable that will store the max_possible gain we will set it to 0 initially and our goal is to find the window in which we buy and sell such that we get the max_gain to be the highest possible. so the logic is to start from the left and keep it as a potential buy and then we move to the right if we see a smaller value than our current potential buy we will move the left to that value and start the window again and at each point we will calculate the difference if its greater than the current max_gain we update it if not we will not do the transction and we will do this till left reaches the end of the prices list
        max_gain=0
        left=0
        if not prices:
            return 0
        for right in range(1,len(prices)):
            if prices[right] <prices[left]:
                left=right
            else:
                max_gain= max(max_gain,prices[right]-prices[left])
        return max_gain

        