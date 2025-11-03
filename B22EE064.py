from collections import deque

class B22EE064:
    
    def __init__(self, initial_state):
        
        self.graph = {'nodes': set(), 'edges': set()}
        self.node_colors = {}
        self.domains = {}
        self.available_colors = initial_state['available_colors']
        self._update_internal_state(initial_state)

    def _update_internal_state(self, visible_state):
        
        for node in visible_state['visible_graph']['nodes']:
            self.graph['nodes'].add(node)
            if node not in self.domains:
                self.domains[node] = list(self.available_colors)

        for u, v in visible_state['visible_graph']['edges']:
            self.graph['edges'].add(tuple(sorted((u, v))))

        for node, color in visible_state['node_colors'].items():
            if color is not None:
                if self.node_colors.get(node) != color:
                    self.node_colors[node] = color
                    self.domains[node] = [color]
            elif node in self.node_colors:
                 del self.node_colors[node]
                 self.domains[node] = list(self.available_colors)

    def get_next_move(self, visible_state):
        
        # 1. Complete: Color karta hai.
        # 2. Correct: Conflicts remove karta hai.
        # 3. Explore: Known map ko expand karta hai jo graph dikh rah hai usme.
        
        self._update_internal_state(visible_state)
        current_node = visible_state['current_node']

        # GOAL 1: Ye graph ko color karta hai
        uncolored_nodes = sorted([n for n in self.graph['nodes'] if n not in self.node_colors])
        if uncolored_nodes:
            target_node = uncolored_nodes[0]
            return self._move_towards_target(current_node, target_node)

        # GOAL 2: CORRECT karta hai mistakes ko jo bhi hai known graph mai
        conflicts = self._get_conflicts()
        if conflicts:
            target_node = conflicts[0]
            return self._move_towards_target(current_node, target_node)

        # GOAL 3: EXPLORE karta hai dekhne ke liye ki graph incomplete to nahi hai
        other_visible_nodes = sorted([n for n in visible_state['visible_graph']['nodes'] if n != current_node])
        if other_visible_nodes:
            return {'action': 'move', 'node': other_visible_nodes[0]}

        return {'action': 'move', 'node': current_node}

    def _get_conflicts(self):
       
        conflicts = set()
        for u, v in self.graph['edges']:
            if self.node_colors.get(u) is not None and self.node_colors.get(u) == self.node_colors.get(v):
                conflicts.add(u)
                conflicts.add(v)
        return sorted(list(conflicts))

    def _move_towards_target(self, current, target):
        
        if current == target:
            return {'action': 'move', 'node': current}
        path = self._find_shortest_path(current, target)
        if path and len(path) > 1:
            return {'action': 'move', 'node': path[1]}
        return {'action': 'move', 'node': current} # Stay if no path found

    def get_color_for_node(self, node_to_color, visible_state):
        
        self._update_internal_state(visible_state)
        if node_to_color in self.node_colors:
            self.domains[node_to_color] = list(self.available_colors)

        csp_solution = self._solve_csp()

        if csp_solution and node_to_color in csp_solution:
            chosen_color = csp_solution[node_to_color]
        else:
            neighbor_colors = {self.node_colors.get(n) for n in self._get_neighbors(node_to_color)}
            potential_colors = sorted([c for c in self.available_colors if c not in neighbor_colors])
            chosen_color = potential_colors[0] if potential_colors else sorted(self.available_colors)[0]
        
        return {'action': 'color', 'node': node_to_color, 'color': chosen_color}

    # --- CSP SOLVER AND GRAPH HELPERS ---

    def _get_neighbors(self, node):
        neighbors = set()
        for u, v in self.graph['edges']:
            if u == node: neighbors.add(v)
            elif v == node: neighbors.add(u)
        return list(neighbors)

    def _find_shortest_path(self, start, end):
        if start == end: return [start]
        queue = deque([(start, [start])])
        visited = {start}
        while queue:
            current, path = queue.popleft()
            for neighbor in sorted(self._get_neighbors(current)):
                if neighbor == end: return path + [neighbor]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        return None

    def _solve_csp(self):
        assignment = self.node_colors.copy()
        domains = {node: list(dom) for node, dom in self.domains.items()}
        if not self._ac3(domains): return None
        return self._backtrack(assignment, domains)

    def _backtrack(self, assignment, domains):
        if len(assignment) == len(self.graph['nodes']): return assignment
        var = self._select_unassigned_variable(assignment, domains)
        if var is None: return None 
        for value in sorted(self._order_domain_values(var, domains)):
            if self._is_consistent(var, value, assignment):
                assignment[var] = value
                new_domains = {k: list(v) for k, v in domains.items()}
                new_domains[var] = [value]
                if self._forward_check_propagate(new_domains, var):
                    result = self._backtrack(assignment, new_domains)
                    if result is not None: return result
                del assignment[var]
        return None

    def _forward_check_propagate(self, domains, new_var):
        for neighbor in self._get_neighbors(new_var):
            if new_var in domains and domains[new_var] and domains[new_var][0] in domains[neighbor]:
                domains[neighbor].remove(domains[new_var][0])
                if not domains[neighbor]: return False
        return True
    
    def _select_unassigned_variable(self, assignment, domains):
        unassigned = sorted([n for n in self.graph['nodes'] if n not in assignment])
        if not unassigned: return None
        return min(unassigned, key=lambda var: len(domains.get(var, self.available_colors)))
        
    def _order_domain_values(self, var, domains):
        return domains.get(var, self.available_colors)

    def _is_consistent(self, var, value, assignment):
        for neighbor in self._get_neighbors(var):
            if assignment.get(neighbor) == value: return False
        return True

    def _ac3(self, domains):
        queue = deque(list(self.graph['edges']))
        while queue:
            u, v = queue.popleft()
            if self._revise(domains, u, v):
                if not domains.get(u): return False
                for neighbor in self._get_neighbors(u):
                    if neighbor != v: queue.append((neighbor, u))
        return True

    def _revise(self, domains, i, j):
        revised = False
        domain_i = domains.get(i, [])
        domain_j = domains.get(j, [])
        values_to_remove = []
        for x in domain_i:
            if not any(x != y for y in domain_j):
                values_to_remove.append(x)
        if values_to_remove:
            domains[i] = [v for v in domain_i if v not in values_to_remove]
            revised = True
        return revised

