# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        while head is not None and head.val==val:
            head=head.next
        d=ListNode() 
        d.next=head
        prev=d
        cur=head
        while cur is not None:
            if cur.val==val:
                cur=cur.next
            else:
                prev.next=cur
                prev=cur
                cur=cur.next
        prev.next=cur
        return d.next        


        '''if head is None:
            return head

        temp=head
        prev=head
        while temp.next is not None:
            if temp.val == val:
                prev.next=prev.next.next
            temp=temp.next
            prev=temp    
        return head '''   

