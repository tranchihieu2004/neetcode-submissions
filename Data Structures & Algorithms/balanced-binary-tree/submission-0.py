# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root):
            # 1. Điều kiện dừng (Base case):
            # Một nút rỗng (None) luôn được coi là cân bằng (True) và có chiều cao là 0.
            if not root:
                return [True, 0]

            # 2. Đệ quy hỏi thông tin từ nhánh trái và nhánh phải:
            # left có dạng [trái_cân_bằng_không, chiều_cao_trái]
            # right có dạng [phải_cân_bằng_không, chiều_cao_phải]
            left, right = dfs(root.left), dfs(root.right)

            # 3. Kiểm tra xem nút hiện tại có cân bằng không:
            # Cần thỏa mãn ĐỒNG THỜI 3 điều kiện:
            # - left[0]: Toàn bộ nhánh con bên trái phải cân bằng
            # - right[0]: Toàn bộ nhánh con bên phải phải cân bằng
            # - abs(left[1] - right[1]) <= 1: Chênh lệch chiều cao hai bên không vượt quá 1
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            # 4. Báo cáo kết quả lên cho nút cha:
            # Trả về [trạng thái cân bằng của nút hiện tại, chiều cao tính từ nút hiện tại]
            return [balanced, 1 + max(left[1], right[1])]

        # 5. Bắt đầu chạy từ gốc và chỉ lấy phần tử [0] (True/False) làm đáp án cuối cùng
        return dfs(root)[0]