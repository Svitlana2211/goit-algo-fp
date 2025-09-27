import uuid
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque
import matplotlib.colors as mcolors


# ==== Клас вузла бінарного дерева ====

class Node:
    def __init__(self, key, color="#D3D3D3"):
        self.val = key
        self.color = color
        self.left = None
        self.right = None
        self.id = str(uuid.uuid4())


# ==== Побудова дерева ====

def build_sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


def reset_colors(root):
    for node in traverse_all_nodes(root):
        node.color = "#D3D3D3"


def traverse_all_nodes(root):
    """Проходить дерево в ширину, щоб отримати всі вузли"""
    queue = deque([root])
    visited = set()
    result = []

    while queue:
        node = queue.popleft()
        if node.id not in visited:
            visited.add(node.id)
            result.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result


# ==== Обходи дерева ====

def dfs_nodes(root):
    stack = [root]
    visited = set()
    order = []

    while stack:
        node = stack.pop()
        if node.id not in visited:
            visited.add(node.id)
            order.append(node)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    return order


def bfs_nodes(root):
    queue = deque([root])
    visited = set()
    order = []

    while queue:
        node = queue.popleft()
        if node.id not in visited:
            visited.add(node.id)
            order.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return order


# ==== Графіка та анімація ====

def get_gradient_colors(n, start="#0A1172", end="#87CEFA"):
    cmap = mcolors.LinearSegmentedColormap.from_list("custom", [start, end])
    return [mcolors.to_hex(cmap(i / (n - 1))) for i in range(n)]


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val, ref=node)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def animate_traversal(root, node_list, title_prefix):
    G = nx.DiGraph()
    pos = {root.id: (0, 0)}
    G = add_edges(G, root, pos)

    colors = get_gradient_colors(len(node_list))

    fig, ax = plt.subplots(figsize=(8, 5))

    def update(frame):
        if frame >= len(node_list):
            return

        current_node = node_list[frame]
        current_node.color = colors[frame]

        for n in G.nodes:
            ref_node = G.nodes[n]["ref"]
            G.nodes[n]["color"] = ref_node.color

        ax.clear()
        node_colors = [G.nodes[n]["color"] for n in G.nodes]
        labels = {n: G.nodes[n]["label"] for n in G.nodes}
        nx.draw(G, pos=pos, labels=labels, arrows=False,
                node_size=2500, node_color=node_colors, ax=ax)
        ax.set_title(f"{title_prefix}: крок {frame + 1} — Відвідано {current_node.val}")

    ani = FuncAnimation(fig, update, frames=len(node_list) + 1, interval=1000, repeat=False)
    plt.show()


# ==== Запуск ====

if __name__ == "__main__":
    root = build_sample_tree()

    # DFS Анімація
    dfs_order = dfs_nodes(root)
    animate_traversal(root, dfs_order, "DFS")

    # Скидання кольорів
    reset_colors(root)

    # BFS Анімація
    bfs_order = bfs_nodes(root)
    animate_traversal(root, bfs_order, "BFS")
