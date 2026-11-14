from collections import deque
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.q = deque()
        self.cache = {}
        self.active = {}

    def get(self, key: int) -> int:
        if key in self.cache:
            self.q.append(key)
            self.active[key] += 1
            return self.cache[key]
        else:
            return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value
            self.active[key] += 1
            self.q.append(key)
        else:
            if len(self.q) >= self.capacity:
                while self.q:
                    curr = self.q.popleft()
                    if self.active[curr] == 0:
                        del self.cache[curr]
                        del self.active[curr]
                        break
                    else:
                        self.active[curr] -= 1

            self.cache[key] = value
            self.active[key] = 0
            self.q.append(key)
        

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
