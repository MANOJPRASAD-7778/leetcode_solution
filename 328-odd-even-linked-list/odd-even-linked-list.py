# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        even=[]
        odd=[]
        temp= head
        i=1
        while temp is not None:
            if i%2==0:
                even.append(temp.val)
            else:
                odd.append(temp.val) 
            i+=1
            temp=temp.next 
        total=[] 
        total=odd+even
        temp=head
        for i in total:
            temp.val=i
            temp=temp.next
        return head    

          
 
