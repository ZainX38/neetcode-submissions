# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        There's a few different ways to do it. The easy way is using DFS with recursion.
        - Check if there's a root, and if there is, thats +1 depth
        - Recurisiverly check left and right side of tree to see their depth
        - To recurisiverly check their depth, start from root and do 
        1 + (DFS(left), DFS(right))

        Time complexity: O(n) as every single node is checked
        Space complexity: O(depth) on average but if tree is unbalanced, O(n)
        '''


        # Base case
        if not root:
            return 0

        # Checks left and right side of root
        # Checks which one is bigger, whether left or right
        # Gets the bigger one and adds 1 (which is the depth of root) and returns
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
