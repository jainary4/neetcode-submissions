from collections import defaultdict
'''the idea here is that we need to store the values and timestamp for a given key and we can have multiple entries for a given key so we will store the values as such : [(time1, value1,(time2,value2)...] now when we want to extract the value in get we use binary search because we return the value which statifies timestamp_saved <=timestamp and we will return the largest of the time stamp's corresponding value that is why we will do a binary search entires[mid][0] <= timestamp have a potential value to return we can save response= rntries[mid][1] and we can look for a value on the right side that might still be timestamp_saved <= timestamp if entries[mid][0] > timestamp we will look to the left and entries is just the list [(time,values)] and mid is the index of them and since it is given that timestamps of set are strictly increasing if we use gets(key) on the dict we will get a list of tuples that are sorted for increasing timestamps.'''
class TimeMap:


    def __init__(self):
        self.hash_map= defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        # here we set the tuple and we will append it to the key because each key has a list as its corresponding value
        self.hash_map[key].append((timestamp,value))

        

    def get(self, key: str, timestamp: int) -> str:
        # here we need to use the fact that the the list for each key is sorted for timestamps
        time_value_list= self.hash_map.get(key)
        if not time_value_list:
            return ""
        left= 0 
        right= len(time_value_list)-1
        result=""
        while left<=right:
            mid= (left+right)//2
            if time_value_list[mid][0]<=timestamp:
                result= time_value_list[mid][1]
                left= mid+1
            else:
                right= mid-1

        return result

        
