# Định nghĩa cấu trúc của một nút (node) trong cây nhị phân.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:

    def isSubtree(
        self, root: Optional[TreeNode], subRoot: Optional[TreeNode]
    ) -> bool:
        # Trường hợp cơ sở 1: Nếu cây con (subRoot) rỗng (None),
        # thì nó luôn được coi là cây con của bất kỳ cây nào (kể cả cây rỗng).
        if not subRoot:
            return True

        # Trường hợp cơ sở 2: Nếu cây chính (root) rỗng (None) mà subRoot không rỗng,
        # thì chắc chắn không thể tìm thấy subRoot bên trong root.
        if not root:
            return False

        # Kiểm tra xem cây bắt đầu tại nút 'root' hiện tại có giống hệt 'subRoot' không.
        if self.sameTree(root, subRoot):
            return True

        # Nếu tại nút hiện tại chưa khớp, tiếp tục đệ quy tìm kiếm ở nhánh con bên trái
        # HOẶC nhánh con bên phải của 'root'. Chỉ cần 1 trong 2 nhánh tìm thấy là đủ.
        return self.isSubtree(root.left, subRoot) or self.isSubtree(
            root.right, subRoot
        )

    def sameTree(
        self, root: Optional[TreeNode], subRoot: Optional[TreeNode]
    ) -> bool:
        # Trường hợp cơ sở 1: Cả 2 nút đều rỗng -> hai nhánh tại vị trí này giống nhau.
        if not root and not subRoot:
            return True

        # Trường hợp 2: Cả 2 nút đều tồn tại VÀ có giá trị (val) bằng nhau ->
        # Tiếp tục kiểm tra đồng thời cả nhánh con bên trái VÀ bên phải của cả 2 cây.
        if root and subRoot and root.val == subRoot.val:
            return self.sameTree(root.left, subRoot.left) and self.sameTree(
                root.right, subRoot.right
            )

        # Trường hợp còn lại (1 trong 2 nút rỗng, hoặc giá trị của 2 nút khác nhau) -> không giống nhau.
        return False