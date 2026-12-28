# Input: head = [3,2,0,-4], pos = 1
# Output: tail connects to node index 1
# Explanation: There is a cycle in the linked list, where tail connects to the second node.

class ListNode:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next
head = ListNode(3,ListNode(2,ListNode(0,ListNode(-4))))
head.next.next.next.next = head.next  # Create a cycle for testing

class Solution:
    def detectCycle(self, head: [ListNode]) -> [ListNode]:
        s=head
        f=head
        clycle=False

        while f != None and f.next != None:
            s=s.next
            f=f.next.next

            if s==f:
                clycle = True
                break

        if clycle:
            s=head
            while s!=f:
                s=s.next
                f=f.next
            return s
        return None

obj = Solution()
result = obj.detectCycle(head)
if result:
    print(f"Cycle detected at node with value: {result.data}")  