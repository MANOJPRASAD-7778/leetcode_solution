# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        value=[]
        temp=head
        while temp is not None:
            value.append(temp.val)
            temp=temp.next
        return value==value[::-1]    
        