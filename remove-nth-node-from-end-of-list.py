class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        root = ListNode(0, head)
        leader = root
        follower = root

        for _ in range(n + 1):
            leader = leader.next

        while leader:
            leader = leader.next
            follower = follower.next

        follower.next = follower.next.next
        return root.next
