# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # dfs traverse all nodes, when the current node value is smaller than prev node value, break.
        # when the current node value is bigger than prev value, res += 1, continue

        def dfs(node, maxVal):
            if not node:
                return 0

            count = 1 if node.val >= maxVal else 0
            maxVal = max(maxVal, node.val)
            return count + dfs(node.left, maxVal) + dfs(node.right, maxVal)
        
        return dfs(root, -101)
            

