class ListNode:
    def __init__(self):
        self.left=None
        self.right=None
        self.val=None
        self.key=None

class LRUCache:

    def __init__(self, capacity: int):
        self.left, self.right = ListNode(), ListNode()
        self.left.right = self.right
        self.right.left= self.left
        self.cache={}
        self.capacity = capacity
    
    def remove(self, node: ListNode) -> None:
        if node.left:
            node.left.right=node.right
        if node.right:
            node.right.left=node.left

    def insert(self, node:ListNode, left: ListNode, right:ListNode) -> None:
        left.right = node
        node.left = left
        right.left=node
        node.right=right

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        cur = self.cache[key]
        self.remove(cur)
        # move to right-end
        self.insert(cur, self.right.left, self.right)
        return cur.val

    def put(self, key: int, value: int) -> None:
        cur = None
        if key not in self.cache:
            if self.capacity == len(self.cache.keys()):
                # del left-end
                left = self.left.right
                self.remove(left)
                self.cache.pop(left.key, None)
            # add new node
            cur = ListNode()
            cur.val = value
            cur.key= key
            self.cache[key] = cur
            # move new node to right end
            self.insert(cur, self.right.left, self.right)
        else:
            cur = self.cache[key]
            cur.val = value
            self.remove(cur)
            # move new node to right end
            self.insert(cur, self.right.left, self.right)
        
        
            
             
            
            


