class ListNode:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = ListNode(-1, -1)  # Dummy head
        self.tail = ListNode(-1, -1)  # Dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_node(self, node: ListNode):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def remove_node(self, node: ListNode):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def move_to_head(self, node: ListNode):
        self.remove_node(node)
        self.add_node(node)

    def pop_tail(self) -> ListNode:
        tail_node = self.tail.prev
        self.remove_node(tail_node)
        return tail_node

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.dll = DoublyLinkedList()

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.dll.move_to_head(node)
            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.dll.remove_node(node)
            del self.cache[key]
        if len(self.cache) > self.capacity:
            tail_node = self.dll.pop_tail()
            del self.cache[tail_node.key]

        node = ListNode(key, value)
        self.dll.add_node(node)
        self.cache[key] = node

# Input
# ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
# [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
# Output
# [null, null, null, 1, null, -1, null, -1, 3, 4]

head = LRUCache(2)
head.put(1, 1)
head.put(2, 2)
print(head.get(1))  # returns 1
head.put(3, 3)      # evicts key 2  
print(head.get(2))  # returns -1 (not found)
head.put(4, 4)      # evicts key 1
print(head.get(1))  # returns -1 (not found)
print(head.get(3))  # returns 3
print(head.get(4))  # returns 4

