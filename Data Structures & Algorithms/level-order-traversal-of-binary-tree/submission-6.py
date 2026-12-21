# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # we can use a queue to perform BFS
        # for each level, based on the queue size we can add the elements into a list and append to result upto the level size
        # then pop those element, while add their children into the queue

        # if not root:
        #     return []

        # res = []

        # queue = deque([root])

        # while queue:

        #     level_size = len(queue)
        #     current_level = []

        #     for _ in range(level_size):
        #         node = queue.popleft()
        #         current_level.append(node.val)
                
        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)

        #     res.append(current_level)

        # return res

        # dfs, for dfs we have to use recursion, recursively go to each level and keep track of the depth
        # we keep append values to res[depth], if new level is found ( depth = len(res ), we create a new list in result


        res = []

        def dfs(node, depth):

            if not node:
                return None
            
            if len(res) == depth:
                res.append([])

            res[depth].append(node.val)

            dfs(node.left, 1 + depth)
            dfs(node.right, 1 + depth)
        
        dfs(root, 0)
        return res
            

