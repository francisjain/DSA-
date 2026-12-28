# 1171. Remove Zero Sum Consecutive Nodes from Linked List
# Input: head = [1,2,-3,3,1]
# Output: [3,1]
# Note: The answer [1,2,1] would also be accepted.
# Input: head = [1,2,3,-3,4]
# Output: [1,2,4]
# Example 3:
# Input: head = [1,2,3,-3,-2]
# Output: [1]

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeZeroSumSublists(self, head: ListNode) -> ListNode:
        prefixsum = 0
        dummyNode = ListNode(0)
        dummyNode.next = head
        curr = dummyNode
        seen = dict()

        while curr:
            prefixsum += curr.val
            if prefixsum in seen:
                past = seen[prefixsum]
                temp = past.next
                currSum = prefixsum
                while temp != curr:
                    currSum += temp.val
                    del seen[currSum]
                    temp = temp.next
                past.next = curr.next
            else:
                seen[prefixsum] = curr
            curr = curr.next
        return dummyNode.next

obj = Solution()
# Test case 1
head1 = ListNode(1, ListNode(2, ListNode(-3, ListNode(3, ListNode(1)))))
result1 = obj.removeZeroSumSublists(head1)
# Print the result for test case 1
current = result1
while current:
    print(current.val, end=" -> ")
    current = current.next
print("None")   

obj = Solution()
# Test case 2
head2 = ListNode(1, ListNode(2, ListNode(3, ListNode(-3, ListNode(4)))))
result2 = obj.removeZeroSumSublists(head2)
# Print the result for test case 2
current = result2
while current:
    print(current.val, end=" -> ")
    current = current.next
print("None")       