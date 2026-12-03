class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def getIntersectionNode(self, headA, headB):
        pointer_a = headA
        pointer_b = headB

        while pointer_a is not pointer_b:
            if pointer_a is None:
                pointer_a = headB
            else:
                pointer_a = pointer_a.next

            if pointer_b is None:
                pointer_b = headA
            else:
                pointer_b = pointer_b.next

        return pointer_a  