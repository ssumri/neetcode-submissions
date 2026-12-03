# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # head becomes the dummy node
        newhead = ListNode()
        curr = newhead

        # fixing the dummy node?
        # if newhead == None:
        #     newhead = list1 if list1.val < list2.val else list2
        #     curr = newhead

        while list1 and list2:

            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next

            elif list2.val < list1.val:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        if list1:
            curr.next = list1

        if list2:
            curr.next = list2

        #ignore first value on return
        return newhead.next 
        