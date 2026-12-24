# Definition for singly-linked list.
import math
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
       
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        temp=head
        count=0
        while temp is not None:
            temp=temp.next
            count+=1
        tem=head
        for i in range(count//2):
            tem=tem.next
        
        return tem

    

        