# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        # rules
        # - left node less that parent
        # - right node greater than parent
        # - above should be true for each subtree

        # we can use dfs, keep recursively travesing the tree and passing left and right boundary at each step
        # each node in the tree on the left side should be less the parent node and also less that the root node
        # so if we are going left, we need to borrow the left boundary from parent and choose the right boundary as parent value
        # if we are going right, we need to borrow the right boundary from parent and choose the left boundary as parent value

        def dfs(node, left, right):

            if not node:
                return True

            if not (left < node.val < right):
                return False

            return dfs(node.left, left, node.val) and dfs(node.right, node.val, right)
        
        return dfs(root, float("-inf"), float("inf"))