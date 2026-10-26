# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        dic = {}
        # 왼쪽 dfs 이므로, 같은 depth라고 한다면 후에 발견된 node가 무조건 오른쪽
        def traverse(node, depth, dic):
            if depth in dic:
                dic[depth] = node
            elif depth not in dic:
                dic[depth] = node
            
            if node.left:
                traverse(node.left, depth+1, dic)
            if node.right:
                traverse(node.right, depth+1, dic)
                

        traverse(root, 0, dic)
        
        answer = []
        for i in dic:
            answer.append(dic[i].val)
        return answer