from collections import OrderedDict
class LRUCache:
    '''
    [1, 3], [2, 9]
    lru     most recent
    get[1]
    [2, 9], [1, 3]
    '''

    def __init__(self, capacity: int):
        self.cap = capacity 
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
            self.cache[key] = value
            return
            
        elif len(self.cache) >= self.cap:
            self.cache.popitem(last = False)

        self.cache[key] = value
        
