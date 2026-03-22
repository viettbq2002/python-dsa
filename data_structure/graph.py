class Node:
    def __init__(self, data):
        self.data = data
        self.neighbors = []


def createAdjacencyList(nodes: list[Node]) -> dict:
    adjacency_list = {}
    for node in nodes:
        adjacency_list[node.data] = [neighbor.data for neighbor in node.neighbors]
    return adjacency_list


def bfs(startNode: Node) -> list:
    visited = set()
    queue = [startNode]
    result = []

    while queue:
        current_node = queue.pop(0)
        if current_node not in visited:
            visited.add(current_node)
            result.append(current_node.data)
            queue.extend(current_node.neighbors)

    return result


def dfs_iterative(startNode: Node) -> list:
    stack = [startNode]
    visited = set()
    result = []
    while stack:
        current_node = stack.pop()
        if current_node not in visited:
            visited.add(current_node)
            result.append(current_node.data)
            for neighbor in current_node.neighbors:
                if neighbor not in visited:
                    stack.append(neighbor)
    return result


def dfs_recursion(currentNode: "Node", visited: set, result: list):
    # Base case: if we've already visited this node, return
    if currentNode in visited:
        return

    # Mark this node as visited
    visited.add(currentNode)

    # Record this node's data
    result.append(currentNode.data)
    print(f"Visited: {currentNode.data}")  # Visualization: printing node visit

    # Explore each neighbor recursively
    for neighbor in currentNode.neighbors:
        print(f"Going from {currentNode.data} to {neighbor.data}")  # Visualization
        dfs_recursion(neighbor, visited, result)
