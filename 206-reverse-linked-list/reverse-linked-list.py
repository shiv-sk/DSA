# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return head
        node_list = []
        while head:
            node_list.append(head.val)
            head = head.next
        node_list.reverse()
        new_head = ListNode(node_list[0])
        temp = new_head
        for i in range(1, len(node_list)):
            
            node = ListNode(node_list[i])
            temp.next = node
            temp = temp.next
        return new_head