# Input: head = [1,2,3,4,5]
# Output: [5,4,3,2,1]

class ListNode:
    def __init__(self, data=0, next=None):
        self.data = data
        self.next = next

head = ListNode(1,ListNode(2,ListNode(3,ListNode(4,ListNode(5)))))


class Solution:
    def reverseList(self,head:ListNode):
        currN = head
        nextN = None
        prevN = None

        while currN is not None:
            nextN=currN.next
            currN.next=prevN
            prevN = currN
            currN = nextN

        return prevN
    
obj = Solution()
result = obj.reverseList(head)
# Print the values of the nodes in the reversed list

while result is not None:
    print(result.data, end=" ")
    result = result.next

