from collections import Counter
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        m1= Counter(nums)
        for key , value in m1.items():
            if value > 1:
                return key
