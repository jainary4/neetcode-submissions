class LRUCache:

    def __init__(self, capacity: int):
        self.cache= {}
        self.capacity=capacity 
        

    def get(self, key: int) -> int:
        '''we follow the idea that when an element is requested it has become the MRU so we need to update its position in the cache and put it in the front as well'''
        if key not in self.cache:
            return -1 
        
        value=self.cache[key]
        # here is where the trick comes in we remove the element with the key and then we add it back this way we are preserving the order of LRU and MRU since the value associated with the key is asked it has just become the most recently used so it needs to be at the back of the cache dict. 
        self.cache.pop(key)
        self.cache[key]=value # now the key and the value are at the end of the dict. 
        return value
        

    def put(self, key: int, value: int) -> None:
        ''' here as well we need follow the same idea we first check if the element we are adding is already in the cache or not if it is we need to update its position and add it to the back'''
        if key in self.cache:
            self.cache.pop(key)
            self.cache[key]= value # this will add it to the back
            return

        # now we need to check if the cache is at capicity or not first if it is then we need to remove the element at the front which is the least recently used and that will make space in the cache and then we can add the key and its value
        if len(self.cache)==self.capacity:
            LRU_key= next(iter(self.cache)) # iter makes an iterator of self.cache keys arranged in LRU order LRU at the start and MRU at the end
            self.cache.pop(LRU_key)
            self.cache[key]=value
            return
        else:
            self.cache[key]=value
        
