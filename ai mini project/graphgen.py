import tkinter as tk
from tkinter import ttk, messagebox
import heapq
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = set([start])
    traversal = []

    while queue:
        path = queue.popleft()
        node = path[-1]

        traversal.append(node)

        if node == goal:
            return traversal, path

        for neighbor, cost in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return traversal, None


def dfs(graph, start, goal):
    stack = [[start]]
    visited = set()
    traversal = []

    while stack:
        path = stack.pop()
        node = path[-1]

        if node in visited:
            continue

        visited.add(node)
        traversal.append(node)

        if node == goal:
            return traversal, path

        for neighbor, cost in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append(path + [neighbor])

    return traversal, None


def uniform_cost_search(graph, start, goal):
    pq = [(0, [start])]
    visited = {}

    traversal = []

    while pq:
        cost, path = heapq.heappop(pq)
        node = path[-1]

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost
        traversal.append(node)

        if node == goal:
            return traversal, path, cost

        for neighbor, edge_cost in graph.get(node, []):
            heapq.heappush(pq, (cost + edge_cost, path + [neighbor]))

    return traversal, None, None


def draw_graph(edges, traversal, final_path):
    G = nx.DiGraph()

    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    pos = nx.circular_layout(G)

    plt.figure(figsize=(10, 7))
    plt.title("Search Algorithm Simulation", fontsize=16)

    node_colors = []

    for node in G.nodes():
        if traversal and node in traversal:
            node_colors.append("#ff006e")
        else:
            node_colors.append("#8338ec")

    edge_colors = ["#3a86ff"] * len(G.edges())

    if final_path:
        path_edges = list(zip(final_path, final_path[1:]))

        edge_colors = []

        for edge in G.edges():
            if edge in path_edges:
                edge_colors.append("#06d6a0")
            else:
                edge_colors.append("#adb5bd")

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=node_colors,
        node_size=2200,
        font_size=12,
        font_color="white",
        font_weight="bold",
        edge_color=edge_colors,
        width=3
    )

    edge_labels = nx.get_edge_attributes(G, 'weight')

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels,
        font_size=10
    )

    plt.show()


class GraphSearchApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Smart Route Explorer")
        self.root.geometry("1100x720")
        self.root.configure(bg="#10002b")

        self.graph = {}
        self.edges = []

        top_frame = tk.Frame(root, bg="#240046", height=100)
        top_frame.pack(fill="x")

        title = tk.Label(
            top_frame,
            text="SMART ROUTE EXPLORER",
            font=("Impact", 28),
            bg="#240046",
            fg="#ffbe0b"
        )

        title.pack(pady=10)

        subtitle = tk.Label(
            top_frame,
            text="AI Search Algorithms Visualizer",
            font=("Calibri", 13, "bold"),
            bg="#240046",
            fg="white"
        )

        subtitle.pack()

        main_frame = tk.Frame(root, bg="#10002b")
        main_frame.pack(pady=15)

        left_frame = tk.Frame(
            main_frame,
            bg="#3c096c",
            bd=3,
            relief="ridge"
        )

        left_frame.grid(row=0, column=0, padx=20)

        right_frame = tk.Frame(
            main_frame,
            bg="#3c096c",
            bd=3,
            relief="ridge"
        )

        right_frame.grid(row=0, column=1)

        tk.Label(
            left_frame,
            text="GRAPH INPUT",
            font=("Arial Black", 16),
            bg="#3c096c",
            fg="#ffbe0b"
        ).pack(pady=10)

        tk.Label(
            left_frame,
            text="Enter Edges :",
            font=("Calibri", 12, "bold"),
            bg="#3c096c",
            fg="white"
        ).pack()

        self.edge_text = tk.Text(
            left_frame,
            height=12,
            width=40,
            bg="#edf2fb",
            fg="black",
            font=("Consolas", 11),
            insertbackground="black"
        )

        self.edge_text.pack(padx=15, pady=10)

        start_frame = tk.Frame(left_frame, bg="#3c096c")
        start_frame.pack(pady=5)

        tk.Label(
            start_frame,
            text="Start Node",
            font=("Calibri", 11, "bold"),
            bg="#3c096c",
            fg="white"
        ).grid(row=0, column=0, padx=5)

        self.start_entry = tk.Entry(
            start_frame,
            width=10,
            font=("Calibri", 11)
        )

        self.start_entry.grid(row=0, column=1)

        goal_frame = tk.Frame(left_frame, bg="#3c096c")
        goal_frame.pack(pady=5)

        tk.Label(
            goal_frame,
            text="Goal Node",
            font=("Calibri", 11, "bold"),
            bg="#3c096c",
            fg="white"
        ).grid(row=0, column=0, padx=5)

        self.goal_entry = tk.Entry(
            goal_frame,
            width=10,
            font=("Calibri", 11)
        )

        self.goal_entry.grid(row=0, column=1)

        tk.Label(
            left_frame,
            text="Choose Algorithm",
            font=("Calibri", 12, "bold"),
            bg="#3c096c",
            fg="white"
        ).pack(pady=8)

        self.algo_choice = ttk.Combobox(
            left_frame,
            values=["BFS", "DFS", "Uniform Cost Search"],
            state="readonly",
            width=25,
            font=("Calibri", 11)
        )

        self.algo_choice.pack()
        self.algo_choice.set("BFS")

        button_frame = tk.Frame(left_frame, bg="#3c096c")
        button_frame.pack(pady=15)

        run_btn = tk.Button(
            button_frame,
            text="RUN",
            bg="#ff006e",
            fg="white",
            width=10,
            font=("Arial", 11, "bold"),
            command=self.run_search
        )

        run_btn.grid(row=0, column=0, padx=5)

        draw_btn = tk.Button(
            button_frame,
            text="GRAPH",
            bg="#3a86ff",
            fg="white",
            width=10,
            font=("Arial", 11, "bold"),
            command=self.draw_current_graph
        )

        draw_btn.grid(row=0, column=1, padx=5)

        reset_btn = tk.Button(
            button_frame,
            text="RESET",
            bg="#06d6a0",
            fg="black",
            width=10,
            font=("Arial", 11, "bold"),
            command=self.reset_fields
        )

        reset_btn.grid(row=0, column=2, padx=5)

        sample_btn = tk.Button(
            left_frame,
            text="LOAD SAMPLE DATA",
            bg="#ffbe0b",
            fg="black",
            width=25,
            font=("Arial", 11, "bold"),
            command=self.load_sample_graph
        )

        sample_btn.pack(pady=10)

        tk.Label(
            right_frame,
            text="OUTPUT TERMINAL",
            font=("Arial Black", 16),
            bg="#3c096c",
            fg="#ffbe0b"
        ).pack(pady=10)

        self.output = tk.Text(
            right_frame,
            height=28,
            width=55,
            bg="#0b090a",
            fg="#00ff88",
            font=("Consolas", 11),
            insertbackground="white"
        )

        self.output.pack(padx=15, pady=10)

        self.last_traversal = None
        self.last_path = None

    def build_graph(self):

        self.graph = {}
        self.edges = []

        lines = self.edge_text.get("1.0", tk.END).strip().split("\n")

        for line in lines:

            parts = line.split()

            if len(parts) < 2:
                continue

            u = parts[0]
            v = parts[1]

            cost = 1

            if len(parts) == 3:
                cost = int(parts[2])

            self.edges.append((u, v, cost))

            if u not in self.graph:
                self.graph[u] = []

            self.graph[u].append((v, cost))

            if v not in self.graph:
                self.graph[v] = []

    def show_properties(self, algo):

        if algo == "BFS":
            return (
                "\nComplete : YES\n"
                "Optimal : YES\n"
                "Time Complexity : O(b^d)\n"
                "Space Complexity : O(b^d)\n"
            )

        elif algo == "DFS":
            return (
                "\nComplete : NO\n"
                "Optimal : NO\n"
                "Time Complexity : O(b^m)\n"
                "Space Complexity : O(bm)\n"
            )

        elif algo == "Uniform Cost Search":
            return (
                "\nComplete : YES\n"
                "Optimal : YES\n"
                "Time Complexity : O(b^(C*/ε))\n"
                "Space Complexity : O(b^(C*/ε))\n"
            )

    def run_search(self):

        self.output.delete("1.0", tk.END)

        self.build_graph()

        start = self.start_entry.get().strip()
        goal = self.goal_entry.get().strip()

        algo = self.algo_choice.get()

        if start == "" or goal == "":
            messagebox.showerror(
                "Error",
                "Please enter start and goal nodes."
            )
            return

        if start not in self.graph:
            messagebox.showerror(
                "Error",
                "Start node not found in graph."
            )
            return

        traversal = None
        path = None
        cost = None

        if algo == "BFS":
            traversal, path = bfs(self.graph, start, goal)

        elif algo == "DFS":
            traversal, path = dfs(self.graph, start, goal)

        elif algo == "Uniform Cost Search":
            traversal, path, cost = uniform_cost_search(
                self.graph,
                start,
                goal
            )

        self.last_traversal = traversal
        self.last_path = path

        self.output.insert(
            tk.END,
            f"\nALGORITHM : {algo}\n\n"
        )

        self.output.insert(
            tk.END,
            f"TRAVERSAL ORDER\n{traversal}\n\n"
        )

        if path:
            self.output.insert(
                tk.END,
                f"FINAL PATH\n{path}\n\n"
            )
        else:
            self.output.insert(
                tk.END,
                "PATH NOT FOUND\n\n"
            )

        if algo == "Uniform Cost Search":
            self.output.insert(
                tk.END,
                f"TOTAL COST : {cost}\n\n"
            )

        self.output.insert(
            tk.END,
            "ALGORITHM ANALYSIS\n"
        )

        self.output.insert(
            tk.END,
            self.show_properties(algo)
        )

        draw_graph(self.edges, traversal, path)

    def draw_current_graph(self):

        self.build_graph()

        draw_graph(
            self.edges,
            self.last_traversal,
            self.last_path
        )

    def reset_fields(self):

        self.edge_text.delete("1.0", tk.END)

        self.start_entry.delete(0, tk.END)

        self.goal_entry.delete(0, tk.END)

        self.output.delete("1.0", tk.END)

        self.last_traversal = None
        self.last_path = None

    def load_sample_graph(self):

        sample_data = """A B 2
A C 4
B D 1
B E 5
C F 3
D G 2
E G 1
F G 6"""

        self.edge_text.delete("1.0", tk.END)

        self.edge_text.insert(tk.END, sample_data)

        self.start_entry.delete(0, tk.END)
        self.start_entry.insert(0, "A")

        self.goal_entry.delete(0, tk.END)
        self.goal_entry.insert(0, "G")

    
if __name__ == "__main__":

    root = tk.Tk()

    app = GraphSearchApp(root)

    root.mainloop()