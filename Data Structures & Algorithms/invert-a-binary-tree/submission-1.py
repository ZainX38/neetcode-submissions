# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        '''
        Idea is to start at the root, and then swap children, and keep doing this
        recursively until you hit the leaf nodes.

        Because it's recursive, DFS can be used.

        (It can also be done iteratively by using BFS or iterative DFS but the code is
        a bit longer. It's on the solution part of neetcode if you want to check)
        '''

        # Base case
        if not root:
            return None

        # swap the children
        temp = root.left    # save it as it changes, so we need a reference
        root.left = root.right
        root.right = temp

        # Invert the child nodes too recursively
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

