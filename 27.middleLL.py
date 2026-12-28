# Input: head = [1,2,3,4,5]
# Output: [3,4,5]
# Explanation: The middle node of the list is node 3.

# Input: head = [1,2,3,4,5,6]
# Output: [4,5,6]
# Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.

class LinkListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

head = LinkListNode(1)
head.next = LinkListNode(2)
head.next.next = LinkListNode(3)
head.next.next.next = LinkListNode(4)
head.next.next.next.next = LinkListNode(5)  



class Solution:
    # def middleNode(self, head: LinkListNode) -> LinkListNode:
    #     curr = head
    #     count =0

    #     while curr != None:
    #         curr = curr.next
    #         count+=1
    #     curr= head
        
    #     for i in range(count//2):
    #         curr = curr.next
    #     return curr


    def middleNode(self, head: LinkListNode) -> LinkListNode:
        s = head
        f = head

        while f != None and f.next!= None:
            s = s.next
            f=f.next.next

        return s


a = Solution()
result = a.middleNode(head)
# Print the values of the nodes starting from the middle node
while result is not None:
    print(result.value, end=" ")
    result = result.next