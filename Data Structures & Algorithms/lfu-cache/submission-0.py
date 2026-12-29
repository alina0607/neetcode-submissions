
class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.chains = defaultdict(Chain)
        self.minFreq = 0
        
    def use(self, node):
        chain = self.chains[node.freq]
        chain.remove(node)
        if node.freq == self.minFreq and chain.left.next == chain.right:
            self.minFreq += 1
        node.freq += 1
        self.chains[node.freq].insert(node)
    def get(self, key: int) -> int:
        if key in self.cache:
            self.use(self.cache[key])
            return self.cache[key].val
        return -1
    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return
        if key in self.cache:
            self.cache[key].val = value
            self.use(self.cache[key])
            return
        if len(self.cache) == self.cap:
            chain = self.chains[self.minFreq]
            lru = chain.left.next
            chain.remove(lru)
            del self.cache[lru.key]
        self.cache[key] = Node(key, value)
        self.chains[1].insert(self.cache[key])
        self.minFreq = 1



class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None
        self.freq = 1

class Chain:
    def __init__(self):
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left
    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)