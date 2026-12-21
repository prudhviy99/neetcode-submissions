# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        # # use bfs, add to queue, append right most element in the queue after each element in a level is added

        # if not root:
        #     return []

        # queue = deque([root])

        # res = []

        # # for each level we have to maintain the right most value, for we need a while loop inside the main while loop to iterate current level
        # while queue:

        #     rightSide = None
        #     qLen = len(queue)

        #     for _ in range(qLen):
        #         node = queue.popleft()
        #         if node:
        #             rightSide = node
        #             queue.append(node.left)
        #             queue.append(node.right)
        #     if rightSide:
        #         res.append(rightSide.val)

        # return res

    # dfs 
    # simpler implementation, recursively travese depth first, if we go right side first, every new level the first element we see is the right most
    # we need to keep track of depth to understand when we reached a new level 

        res = []

        def dfs(node, depth):
            if not node:
                return None 
            
            if len(res) == depth:
                res.append(node.val)
            
            dfs(node.right, 1 + depth)
            dfs(node.left, 1 + depth)
        
        dfs(root, 0)
        return res