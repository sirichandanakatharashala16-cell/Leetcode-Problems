# Binary Tree Right Side View


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        self.elements = []
        self.rightView(root,0)
        return self.elements
    def rightView(self,root,level):
        if root is None:
            return
        if len(self.elements) == level:
            self.elements.append(root.val)
        self.rightView(root.right,level+1)
        self.rightView(root.left,level+1)
        
