class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if not head or left == right:
            return head

        # 1. Tạo node giả để không phải xử lý riêng trường hợp left == 1
        dummy = ListNode(0, head)
        prev = dummy

        # 2. Di chuyển prev đến node ngay trước vị trí left
        for _ in range(left - 1):
            prev = prev.next

        # 3. curr luôn trỏ vào node đầu tiên của đoạn cần đảo (vị trí left)
        curr = prev.next

        # 4. Đưa lần lượt (right - left) node phía sau curr lên ngay sau prev
        for _ in range(right - left):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next