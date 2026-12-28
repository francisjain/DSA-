# Input: head = [3,2,0,-4], pos = 1
# Output: true
# Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

class ListNode:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next
head = ListNode(3,ListNode(2,ListNode(0,ListNode(-4))))
head.next.next.next.next = head.next  # Create a cycle for testing

class Solution:
    def hasCycle(self, head: [ListNode]) -> bool:
        s=head
        f=head
        while f!=None and f.next != None:
            s=s.next
            f=f.next.next

            if s==f:
                return True
        return False

obj = Solution()
result = obj.hasCycle(head)
print(result)  # Output: True
