# Input: head = [1,2,3,4,5]
# Output: [1,3,5,2,4]

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def oddEvenList(self, head: ListNode) -> ListNode:
        odd = ListNode(-1)
        even= ListNode(-1)

        o=odd
        e=even

        isEVen=False

        while head:
            if isEVen:
                e.next=head
                e=e.next
            else:
                o.next=head
                o=o.next
            isEVen= not isEVen
            head= head.next

        o.next=even.next
        e.next=None
        return odd.next

obj = Solution()
# Test case
head = ListNode(1, ListNode(3, ListNode(3, ListNode(4, ListNode(5)))))
result = obj.oddEvenList(head)
# Print the result
current = result
while current:
    print(current.val, end=" -> ")
    current = current.next
print("None")