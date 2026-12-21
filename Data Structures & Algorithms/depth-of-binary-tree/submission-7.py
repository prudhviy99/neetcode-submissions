# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # two options, using recursion and dfs, check max(leftDepth, rightDepth) recursively and add 1
        # using bfs, maintain a queue, add all elements in the level to queue and for each element, add childre to queue and pop it
        # increase depth by 1 after each level

        # dfs

        # use recursion

        if not root:
            return 0
        
        leftDepth = self.maxDepth(root.left)
        rightDepth = self.maxDepth(root.right)

        return 1 + max(leftDepth, rightDepth)



        # bfs


        # if not root:
        #     return 0

        # depth = 0

        # queue = deque([root])


        # while queue:

        #     level_size = len(queue)

        #     # for every element in the queue, pop them and add childern in queue
        #     for _ in range(level_size):
        #         node = queue.popleft()

        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)

        #     depth += 1
        
        # return depth