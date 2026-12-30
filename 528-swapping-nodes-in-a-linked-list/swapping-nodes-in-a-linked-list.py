# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp=head
        #finding the length of linkelidt it 1 based index so len=1 intially
        length=0
        while temp is not None:
            length+=1
            temp=temp.next
        #staring the first traverseal
    
        temp=head
        for i in range(k-1):
            temp=temp.next
        swap_value1=temp.val#get the first swap value
        
        temp=head
        destination=length-k+1#trying to find anther swaping value
        for i in range(destination-1):
            temp=temp.next

        swap_value2=temp.val
        print(swap_value2)
        temp.val=swap_value1#one value was swaped
           
        #we take anther value from end. we need to change in front also
        temp=head
        for i in range(k-1):
            temp=temp.next
        temp.val=swap_value2   
        return head       

                


 


        