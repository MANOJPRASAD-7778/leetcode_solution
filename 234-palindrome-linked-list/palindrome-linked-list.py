# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        r=[]
        count=0
        temp=head
        while temp is not None:
            r.append(temp.val)  
            count+=1
            temp=temp.next
        t=r[::-1] 
        temp=head
        res=0 
        print(t)  
        for i in t:
            if temp.val==i:
                res+=1
                temp=temp.next
                
        print(res,count)        

        if res==count:
            return True
        else:
            return False            


            
        