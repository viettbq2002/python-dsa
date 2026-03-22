"""
Binary search tree
The left subtree of a node contains only nodes with keys less than the node's key.
The right subtree of a node contains only nodes with keys greater than the node's key.
Both the left and right subtrees must also be binary search trees.
Preorder : root, left, right : time complexity O(n) space complexity O(n)
Inorder : left, node, right : time complexity O(n) space complexity O(n)
Postorder : left, right, root : time complexity O(n) space complexity O(n)
"""

from collections import deque
from typing import Optional


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root == None:
            self.root = Node(data)
        else:
            self._insert(self.root, data)

    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _delete(self, current: Node, data):
        if current is None:
            return current
        if data < current.data:
            current.left = self._delete(current.left, data)
        elif data > current.data:
            current.right = self._delete(current.right, data)
        else:
            # node found
            # no child
            if current.left is None and current.right is None:
                return None
            if current.left is None:
                current = current.right
            elif current.right is None:
                current = current.left

    def _insert(self, current: Node, data):
        if data < current.data:
            if current.left == None:
                current.left = Node(data)
            else:
                self._insert(current.left, data)
        elif data > current.data:
            if current.right == None:
                current.right = Node(data)
            else:
                self._insert(current.right, data)

    def in_order(self, root):
        if root is None:
            return
        self.in_order(root.left)
        print(root.data, end=" ")
        self.in_order(root.right)

    def bfs(self, root):
        if root is None:
            return
        queue = deque([root])
        while queue:
            node = queue.popleft()
            print(node.data, end=" ")
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    def preorder(self, root):
        if root is None:
            return
        print(root.data, end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

    def postorder(self, root): 
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data, end="")
