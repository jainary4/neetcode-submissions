from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''we will use a hash map and we will then have to sort the hash map based on its frequencies meaning its values'''
        m= Counter(nums)
        # we have the element of nums as the key and its fequency as the value we need to now sort the dict we will use a lambda function for this
        sorted_dict= sorted(m.items(), key=lambda x: x[1], reverse=True)
        answer=[]
        for a,b in sorted_dict[0:k]:
            answer.append(a)
        return answer
        