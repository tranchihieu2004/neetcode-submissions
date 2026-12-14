# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0  # Biến toàn cục trong hàm để lưu đường kính lớn nhất tìm được

        def dfs(root):
            nonlocal res  # Cho phép hàm con 'dfs' sửa đổi biến 'res' ở hàm ngoài

            # 1. Điều kiện dừng (Base case): Nếu nút rỗng, chiều cao là 0
            if not root:
                return 0
            
            # 2. Đệ quy tính chiều cao của nhánh con bên trái và bên phải
            left = dfs(root.left)
            right = dfs(root.right)
            
            # 3. Cập nhật kết quả: Đường đi dài nhất đi qua nút hiện tại là (left + right)
            res = max(res, left + right)

            # 4. Trả về chiều cao của nút hiện tại cho nút cha của nó sử dụng
            return 1 + max(left, right)

        dfs(root)  # Bắt đầu duyệt từ gốc
        return res # Trả về đường kính lớn nhất