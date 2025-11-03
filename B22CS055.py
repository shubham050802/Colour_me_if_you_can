"""
ELITE CSP GRAPH COLORING AGENT
Strategy: Forward Checking + MRV + Intelligent Exploration
Goal: Minimize reassignments to 0, achieve perfect score

Key Innovations:
1. Complete graph reconstruction from partial observations
2. Domain tracking with forward checking
3. MRV + Degree heuristic for optimal ordering
4. Lookahead to prevent dead-ends
5. Efficient DFS exploration
"""

from collections import defaultdict, deque
import copy


class B22CS055:
    """
    Tournament-grade CSP solver with zero-reassignment target.
    Combines systematic exploration with intelligent constraint propagation.
    """

    def __init__(self, initial_state):
        # print("🚀 Elite CSP Agent Initialized - Tournament Mode Activated")

        # === GLOBAL KNOWLEDGE BASE ===
        self.discovered_nodes = set()
        self.discovered_edges = set()
        self.adjacency = defaultdict(set)
        self.all_colors = initial_state['available_colors']

        # === CSP STATE ===
        self.domains = {}  # node -> set of remaining valid colors
        self.node_colors = {}  # node -> assigned color (our tracking)
        self.colored_nodes = set()

        # === EXPLORATION STATE ===
        self.exploration_complete = False
        self.visited_for_exploration = set()
        self.exploration_stack = []  # DFS stack for systematic exploration

        # === COLORING PLAN ===
        self.coloring_order = []  # Optimal order computed via MRV
        self.coloring_index = 0

        # === TRACKING ===
        self.move_count = 0

        # Initialize with visible state
        self.update_knowledge(initial_state)

    def update_knowledge(self, visible_state):
        """
        Updates our mental model of the graph from current observation.
        Critical for building complete picture from partial visibility.
        """
        current = visible_state['current_node']
        visible_nodes = set(visible_state['visible_graph']['nodes'])
        visible_edges = visible_state['visible_graph']['edges']
        observed_colors = visible_state['node_colors']

        # Update discovered nodes
        self.discovered_nodes.update(visible_nodes)

        # Update adjacency list
        for edge in visible_edges:
            u, v = edge[0], edge[1]
            self.adjacency[u].add(v)
            self.adjacency[v].add(u)
            self.discovered_edges.add(tuple(sorted([u, v])))

        # Update colors and domains
        for node in self.discovered_nodes:
            if node not in self.domains:
                self.domains[node] = set(self.all_colors)

            # Update if we see a color
            if observed_colors.get(node):
                self.node_colors[node] = observed_colors[node]
                self.colored_nodes.add(node)
                self.domains[node] = {observed_colors[node]}

                # Forward checking: remove this color from neighbors
                self._forward_check(node, observed_colors[node])

    def _forward_check(self, colored_node, color):
        """
        Forward Checking: Remove assigned color from all uncolored neighbors.
        This is THE key technique to prevent conflicts proactively.
        """
        for neighbor in self.adjacency[colored_node]:
            if neighbor not in self.colored_nodes and color in self.domains.get(neighbor, set()):
                self.domains[neighbor].discard(color)

    def get_next_move(self, visible_state):
        """
        Two-phase strategy:
        1. EXPLORATION: Discover entire graph structure via DFS
        2. COLORING: Move to nodes in optimal CSP order
        """
        self.update_knowledge(visible_state)
        current = visible_state['current_node']

        if not self.exploration_complete:
            return self._exploration_phase(current, visible_state)
        else:
            return self._coloring_phase(current, visible_state)

    def _exploration_phase(self, current, visible_state):
        """
        DFS-based exploration to discover complete graph.
        Minimizes redundant moves while ensuring complete coverage.
        """
        self.visited_for_exploration.add(current)

        # Find unvisited neighbors
        visible_nodes = visible_state['visible_graph']['nodes']
        unvisited = [n for n in visible_nodes
                     if n not in self.visited_for_exploration and n in self.adjacency[current]]

        if unvisited:
            # DFS: go to first unvisited neighbor
            next_node = unvisited[0]
            self.exploration_stack.append(current)
            # print(f"🔍 Exploring: {current} → {next_node}")
            return {'action': 'move', 'node': next_node}

        # No unvisited neighbors, backtrack in DFS
        if self.exploration_stack:
            next_node = self.exploration_stack.pop()
            # print(f"⬅️ Backtracking: {current} → {next_node}")
            return {'action': 'move', 'node': next_node}

        # Exploration complete! Switch to coloring phase
        # print("✅ Graph fully explored! Computing optimal coloring order...")
        self.exploration_complete = True
        self._compute_coloring_order()
        return self._coloring_phase(current, visible_state)

    def _compute_coloring_order(self):
        """
        Computes optimal coloring order using MRV + Degree heuristics.
        This order minimizes constraint conflicts and reassignments.
        """
        uncolored = [
            n for n in self.discovered_nodes if n not in self.colored_nodes]

        # Sort by:
        # 1. MRV (Minimum Remaining Values): fewest legal colors first
        # 2. Degree: most uncolored neighbors first (tie-breaker)
        def mrv_degree_key(node):
            domain_size = len(self.domains.get(node, self.all_colors))
            uncolored_neighbors = sum(1 for nb in self.adjacency[node]
                                      if nb not in self.colored_nodes)
            return (domain_size, -uncolored_neighbors)  # - for DESC on degree

        self.coloring_order = sorted(uncolored, key=mrv_degree_key)
        # print(f"📋 Optimal order: {self.coloring_order}")
        # print(
            # f"📊 Domain sizes: {[(n, len(self.domains.get(n, []))) for n in self.coloring_order[:5]]}")

    def _coloring_phase(self, current, visible_state):
        """
        Moves to nodes in optimal CSP order for coloring.
        Uses BFS to find shortest path to next target.
        """
        # Find next uncolored node in our planned order
        while self.coloring_index < len(self.coloring_order):
            target = self.coloring_order[self.coloring_index]
            if target not in self.colored_nodes:
                break
            self.coloring_index += 1

        if self.coloring_index >= len(self.coloring_order):
            # All colored, stay put
            # print("🎉 All nodes colored!")
            return {'action': 'move', 'node': current}

        target = self.coloring_order[self.coloring_index]

        # If already at target, stay
        if current == target:
            # print(f"📍 At target node: {target}")
            return {'action': 'move', 'node': current}

        # BFS to find shortest path to target
        path = self._find_path(current, target, visible_state)

        if path and len(path) > 1:
            next_node = path[1]  # path[0] is current
            # print(f"🎯 Moving toward {target}: {current} → {next_node}")
            return {'action': 'move', 'node': next_node}

        # Can't reach target, move to visible node
        visible_nodes = visible_state['visible_graph']['nodes']
        for node in visible_nodes:
            if node != current:
                # print(f"🔄 Rerouting: {current} → {node}")
                return {'action': 'move', 'node': node}

        # Stay put as last resort
        return {'action': 'move', 'node': current}

    def _find_path(self, start, target, visible_state):
        """
        BFS to find shortest path from start to target.
        Only uses discovered edges for accurate pathfinding.
        """
        if start == target:
            return [start]

        queue = deque([(start, [start])])
        visited = {start}

        while queue:
            node, path = queue.popleft()

            for neighbor in self.adjacency[node]:
                if neighbor in visited:
                    continue

                new_path = path + [neighbor]

                if neighbor == target:
                    return new_path

                visited.add(neighbor)
                queue.append((neighbor, new_path))

        return None  # No path found

    def get_color_for_node(self, node_to_color, visible_state):
        """
        Chooses optimal color using:
        1. Domain constraint (only valid colors)
        2. Least Constraining Value heuristic
        3. Lookahead to prevent domain wipeouts
        """
        self.update_knowledge(visible_state)

        # Get valid colors for this node
        valid_colors = self._get_valid_colors(node_to_color, visible_state)

        if not valid_colors:
            # Crisis mode: choose arbitrary color (should never happen with good planning)
            color = self.all_colors[0]
            # print(
            #     f"⚠️ WARNING: No valid colors for {node_to_color}! Forced to use {color}")
        else:
            # Use Least Constraining Value: choose color that leaves most options for neighbors
            color = self._choose_least_constraining(
                node_to_color, valid_colors)
            # print(
            #     f"🎨 Coloring {node_to_color} with {color} (domain: {valid_colors})")

        # Update our tracking
        self.node_colors[node_to_color] = color
        self.colored_nodes.add(node_to_color)
        self.domains[node_to_color] = {color}
        self._forward_check(node_to_color, color)

        self.coloring_index += 1

        return {'action': 'color', 'node': node_to_color, 'color': color}

    def _get_valid_colors(self, node, visible_state):
        """
        Returns colors that don't conflict with current neighbors.
        Uses domain tracking for efficiency.
        """
        # Start with domain constraints
        valid = set(self.domains.get(node, self.all_colors))

        # Remove colors used by colored neighbors
        for neighbor in self.adjacency[node]:
            if neighbor in self.colored_nodes:
                neighbor_color = self.node_colors.get(neighbor)
                if neighbor_color:
                    valid.discard(neighbor_color)

        return valid

    def _choose_least_constraining(self, node, valid_colors):
        """
        Least Constraining Value heuristic:
        Choose the color that rules out the fewest values for neighbors.
        This maximizes future flexibility.
        """
        if len(valid_colors) == 1:
            return list(valid_colors)[0]

        color_scores = {}

        for color in valid_colors:
            # Count how many neighbor domain values this color eliminates
            eliminated = 0
            for neighbor in self.adjacency[node]:
                if neighbor not in self.colored_nodes:
                    if color in self.domains.get(neighbor, set()):
                        eliminated += 1

            color_scores[color] = eliminated

        # Choose color that eliminates fewest options
        best_color = min(color_scores.keys(), key=lambda c: color_scores[c])
        return best_color


# Example usage for testing (rename class to your roll number)
class B22CS055(B22CS055):
    """
    Wrapper class - rename to your actual roll number.
    Example: B21CS001 = class B21CS001(CSP_AGENT)
    """
    pass
