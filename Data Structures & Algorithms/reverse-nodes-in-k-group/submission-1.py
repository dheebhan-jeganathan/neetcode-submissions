class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # dummy node so there's an idea of "previous node" for the first reversed
        # group to connect back to
        dummy = ListNode(0, head)
        # save one node right before our group each time
        # at the start, that is our dummy node (which is why we created it)
        groupPrev = dummy

        # we can go until the break condition is reached
        while True:
            # helper lets us see the LAST node in the current group
            kth = self.getKth(groupPrev, k)
            # if kth is "None," then the current group isn't long enough,
            # and the problem states we make no changes, so we break
            if not kth:
                break

            # this group will connect to the start of the next group,
            # so we need to keep track of that for later
            groupNext = kth.next

            # reversal logic, same as regular reversing linked list problem
            # curr starts as the node after the group so the reversed group
            # connects back to the rest of the linked list
            prev = groupNext
            curr = groupPrev.next

            while curr != groupNext:
                # remember the original next node before changing pointers
                next_head = curr.next
                # reverse the current node's pointer
                curr.next = prev
                # update prev to the current node
                prev = curr
                # move to the next node
                curr = next_head

            # reconnect the reversed group to the previous group
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp

        return dummy.next

    def getKth(self, curr, k):
        while curr and k > 0:
            curr = curr.next  # advance to the next node
            k -= 1
        return curr