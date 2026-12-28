# Input: head = [1,4,3,2,5,2], x = 3
# Output: [1,2,2,4,3,5]
# Example 2:

# Input: head = [2,1], x = 2
# Output: [1,2]

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def partition(self, head: ListNode, x: int) -> ListNode:
        smaller = ListNode(-1)
        greater = ListNode(-1)

        s=smaller
        g=greater

        curr = head

        while curr:
            if curr.val < x:
                s.next = curr
                s=s.next
            else:
                g.next=curr
                g=g.next

            curr = curr.next

        s.next=greater.next
        g.next=None

        return smaller.next


obj = Solution()
# Test case 1
head1 = ListNode(1, ListNode(4, ListNode(3, ListNode(2, ListNode(5, ListNode(2))))))
x1 = 3
result1 = obj.partition(head1, x1)
# Print the result for test case 1
current = result1
while current:
    print(current.val, end=" -> ")
    current = current.next
print("None")
