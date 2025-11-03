# Colour Me If You Can: CSP Tournament Assignment

A competitive CSP programming assignment where students implement intelligent agents to solve graph coloring problems under partial observability. This assignment combines Constraint Satisfaction Problems (CSP) with the challenge of limited visibility of radius 1 in a tournament setting.

## Assignment Objective

Your task is to develop an intelligent agent to solve the **Graph Coloring Problem** on a graph where only a local portion is visible at any given time. Your agent must utilize CSP reasoning, heuristics, and backtracking search to find a complete and valid coloring for the graph with **minimal reassignments (backtracks)**.

**Primary Goal**: Build a robust agent that can effectively handle partial information to complete the coloring task while aiming for the lowest number of reassignments.

⚠️ **Important Notes:**
- We highly encourage you to go through the entire codebase for better understanding
- **Do not modify** the underlying CSP engine code - evaluation uses the original copy
- Your **only contribution** is the AI agent implementation the `student_template.py` file

## Project Structure


- `student_template.py`: Template file to get you started (**DO FOLLOW NAMING CONVENTIONS AS MENTIONED.**)
- `game_engine.py`: Core CSP engine and game logic (**DO NOT MODIFY**)
- `game_runner.py`: Game referee and validation system (**DO NOT MODIFY**)
- `level1.json`: Sample level configuration for testing your agent

### Key Components

#### Your Implementation (`[YourRollNumber].py`)
This is the **only file you should submit**. Copy the template and implement the `Your_ROLL_NUMBER` class:
- Must implement a **backtracking CSP solver**
- All logic must be contained in a single Python file

#### CSP Engine (`game_engine.py`)
- Constraint validation and propagation
- Graph coloring constraint checking
- Visibility radius management
- Move and color action processing

#### Game Runner (`game_runner.py`)
- Tournament game flow control
- Agent action validation and scoring
- Reassignment/backtrack detection
- Final scoring calculation

#### Level Configuration (`level1.json`)
Sample level with:
- 5-node graph (A, B, C, D, E)
- 3 available colors (Red, Green, Blue)
- Visibility radius of 1 (can only see immediate neighbors)
- Starting position at node A

## Game Rules and Constraints

### 🎯 Goal State
**All nodes are assigned a valid color**, meaning no two adjacent nodes share the same color.

### 👁️ Partial Observability  
The agent sees only the subgraph of nodes within a defined **visibility radius of 1** of the current node. Unseen nodes are unknown until explored.

### 🚶 Agent Movement
The agent can:
- Move to any **uncolored node** within the visible subgraph
- Choose to **stay at the current node**
- Movement must be strategic for gathering information about the graph structure

### 🎨 Color Assignment
Each node must be assigned a color from a **fixed, allowed set** (e.g., Red, Green, Blue) as defined in the level JSON file.

## Constraints

### ⚠️ Coloring Constraint
**Adjacent nodes cannot share the same color** (standard graph coloring constraint).

### 🔄 Algorithm Constraint  
Your agent **must implement a backtracking CSP solver**. You cannot use:
- Local Search algorithms
- Reinforcement Learning approaches
- External graph coloring libraries

### 📁 Code Structure Constraint
- Your agent's logic must be contained within a **single Python file** named `[YourRollNumber].py`
- **Do not modify** other helper files like `game_engine.py`
- Submit only your agent file

## Scoring System

The tournament uses a comprehensive scoring system designed to reward efficient CSP solving:

### 🏆 Points Breakdown

| Action | Points | Description |
|--------|--------|-------------|
| **Correct Coloring** | **+100** | Base points awarded only if the entire graph is fully and correctly colored |
| **Move Penalty** | **-1** | Deducted for every move action (cost of exploration) |
| **Reassignment/Backtrack Penalty** | **-1** | Deducted each time you change a node's color (trial and error cost) |
| **Perfection Bonus** | **+10** | Awarded only for correct coloring with **zero reassignments** |
| **Failure Score** | **-∞** | If graph is not fully and correctly colored at game end |

### 📊 Final Score Calculation

```
Final Score = Base Score - Total Moves - Total Reassignments + Bonuses
```

**Examples:**
- Perfect solution in 8 moves, 0 reassignments: `100 - 8 - 0 + 10 = 102 points`
- Good solution in 12 moves, 3 reassignments: `100 - 12 - 3 + 0 = 85 points`
- Failed solution: `-∞ points`

**Notes:**
- Scores can be negative if penalties exceed base score and bonuses
- Maximum possible score is **110 points** (minus minimum required moves)
- **Reassignments are heavily penalized** - plan your coloring strategy carefully!

## Getting Started

### Setup
1. **Copy** `student_template.py` to `[YourRollNumber].py`
2. **Implement** your CSP agent in the new file
3. **Test** your implementation:
   ```bash
   python game_runner.py
   ```



## Level 1 Example

The provided `level1.json` contains:
```json
{
  "graph": {
    "nodes": ["A", "B", "C", "D", "E"],
    "edges": [["A","B"], ["B","C"], ["C","D"], ["D","E"], ["E","A"], ["A","C"]]
  },
  "pre_colored": {},
  "colors": ["Red", "Green", "Blue"],
  "start_node": "A",
  "visibility_radius": 1
}
```

**Graph Structure**: 5-node cycle with diagonal edge (A-C)  
**Challenge**: Requires exactly 3 colors due to the triangle A-B-C  
**Starting Position**: Node A  
**Visibility**: Can only see immediate neighbors at each step  
**Optimal Strategy**: Plan movement to minimize reassignments while exploring efficiently


## Running and Testing Your Agent

### Testing Your Implementation
```bash
python game_runner.py
```

### Expected Tournament Output
```
Starting CSP Tournament. Agent at: A

--- Step 1 ---
Agent is at 'A'. Requesting next move...
Referee: Moved agent to 'B'. [Move Penalty: -1]
Agent is now at 'B'. Requesting color...
Referee: Assigned color 'Red' to node 'B'.

--- Step 2 ---
Agent is at 'B'. Requesting next move...
Referee: Moved agent to 'C'. [Move Penalty: -1]
Agent is now at 'C'. Requesting color...  
Referee: Assigned color 'Green' to node 'C'.

...

--- Tournament Complete! ---
==================== FINAL SUMMARY ====================
{
  "is_correct": true,
  "nodes_colored": 5,
  "total_nodes": 5,
  "moves_made": 8,
  "reassignments": 0,
  "base_score": 100,
  "move_penalty": -8,
  "reassignment_penalty": 0,
  "perfection_bonus": 10,
  "final_score": 102
}
```

## Tournament Information

🏆 **This is a competitive assignment!** After the submission deadline, all participants' agents will compete in a tournament.

### Tournament Rules
- All agents run on the same set of test levels
- Scoring is based on the official scoring system described above
- Rankings determined by total score across all levels

## Assignment Requirements Summary

✅ **Must Implement**: Backtracking CSP solver with heuristics
✅ **Must Achieve**: Complete and valid graph coloring
✅ **Must Optimize**: Minimize reassignments and moves for tournament ranking

❌ **Cannot Modify**: Game engine or framework files
❌ **Cannot Submit**: Multiple files or renamed framework files

---

## Project Updates and Changes

This repository has been enhanced with the following updates:

### New Features Added
1. **Multiple Test Cases Support**: Modified `game_runner.py` to run multiple test cases at once, allowing comprehensive testing across different graph configurations
2. **AI Agent Implementation**: Added `B22EE064.py` - a sophisticated CSP-solving agent implementing advanced constraint satisfaction techniques
3. **Extended Test Suite**: Added several new test cases to validate agent performance across diverse graph structures and coloring challenges
4. **Bug Fixes**: Fixed import bug - changed import from `template` to `student_template` for proper module resolution

### Recent Commits
- Modified game_runner to support batch testing
- Implemented AI agent with advanced CSP techniques
- Added comprehensive test cases
- Fixed template import bug
- Updated game engine core

---

## AI Agent Implementation: B22EE064.py

### Overview
The `B22EE064.py` agent implements a sophisticated CSP-based approach to solve the graph coloring problem under partial observability. The agent combines classical AI search techniques with modern constraint satisfaction algorithms to efficiently explore and color the graph.

### Core Techniques and Algorithms

#### 1. **Backtracking CSP Solver**
The agent implements a complete backtracking search algorithm (`_backtrack` method) that:
- Recursively assigns colors to nodes
- Backtracks when constraints are violated
- Returns a complete valid assignment when successful
- Uses constraint propagation to prune the search space early

**Implementation**: Lines 123-136

#### 2. **AC-3 Arc Consistency Algorithm**
Implements the AC-3 (Arc Consistency 3) algorithm for constraint propagation:
- Maintains arc consistency across all graph edges
- Reduces domain sizes before backtracking search
- Detects early failures when domains become empty
- Significantly reduces the search space

**Key Methods**:
- `_ac3()` (lines 158-166): Main AC-3 algorithm using a queue-based approach
- `_revise()` (lines 168-179): Domain revision for arc consistency

#### 3. **Forward Checking**
During backtracking, the agent applies forward checking (`_forward_check_propagate`):
- When a variable is assigned, immediately removes that value from neighboring node domains
- Detects constraint violations early
- Prevents futile search in branches that will fail
- Returns false immediately if any domain becomes empty

**Implementation**: Lines 138-143

#### 4. **Minimum Remaining Values (MRV) Heuristic**
The agent uses the MRV heuristic for variable ordering (`_select_unassigned_variable`):
- Selects the unassigned variable with the smallest domain first
- "Fail-first" principle: Tackle the most constrained variables early
- Reduces the branching factor in the search tree
- Leads to faster constraint violation detection

**Implementation**: Lines 145-148

#### 5. **Three-Phase Strategy for Partial Observability**
The agent handles partial observability with a prioritized strategy (`get_next_move`):

**Phase 1 - COMPLETE**: Color uncolored nodes
- Priority: Highest
- Action: Identifies all uncolored nodes and moves toward them
- Goal: Ensure complete graph coverage

**Phase 2 - CORRECT**: Fix conflicts
- Priority: Medium
- Action: Detects coloring conflicts and moves to fix them
- Method: `_get_conflicts()` identifies adjacent nodes with same color

**Phase 3 - EXPLORE**: Map expansion
- Priority: Lowest
- Action: Explores visible nodes to discover unknown graph structure
- Ensures the agent doesn't miss unexplored regions

**Implementation**: Lines 32-58

#### 6. **Breadth-First Search (BFS) Pathfinding**
For navigation in partial observability:
- `_find_shortest_path()` implements BFS to find shortest path between nodes
- Used by `_move_towards_target()` to efficiently navigate to goal nodes
- Ensures optimal movement with minimal move penalties

**Implementation**: Lines 104-115

#### 7. **Dynamic Internal State Management**
The agent maintains comprehensive internal state (`_update_internal_state`):
- Incrementally builds knowledge of the graph structure
- Tracks discovered nodes and edges
- Maintains domain information for each node
- Updates node colorings as they're discovered
- Handles both newly discovered and previously seen nodes

**Implementation**: Lines 13-30

#### 8. **Conflict Detection System**
Robust conflict detection mechanism (`_get_conflicts`):
- Scans all known edges for constraint violations
- Identifies adjacent nodes with identical colors
- Returns sorted list of conflicting nodes for deterministic behavior
- Enables corrective actions during exploration

**Implementation**: Lines 60-67

### Algorithm Workflow

```
1. Initialize with visible state
   ↓
2. Update internal graph representation
   ↓
3. Determine next move using three-phase strategy:
   - Uncolored nodes exist? → Move to color them
   - Conflicts detected? → Move to fix them
   - Unknown regions? → Move to explore
   ↓
4. When at target node, solve CSP:
   a. Apply AC-3 for arc consistency
   b. Use backtracking with MRV heuristic
   c. Apply forward checking during search
   ↓
5. Assign computed color to current node
   ↓
6. Repeat until all nodes are validly colored
```

### Key Design Decisions

1. **Deterministic Behavior**: Uses sorted lists throughout to ensure consistent behavior across runs
2. **Defensive Programming**: Handles edge cases like empty domains, no valid paths, and isolated nodes
3. **Efficiency**: Combines multiple CSP techniques to minimize backtracking and reassignments
4. **Modularity**: Clean separation between movement logic, CSP solving, and graph utilities

### Performance Optimizations

- **Domain Pruning**: AC-3 and forward checking reduce domain sizes early
- **Smart Variable Ordering**: MRV heuristic minimizes search tree size
- **Incremental Graph Building**: Avoids redundant processing of known regions
- **Efficient Path Finding**: BFS ensures minimal movement penalties

### Technical Highlights

- **Pure CSP Approach**: No heuristic search or external libraries, only constraint satisfaction techniques
- **Handles Partial Observability**: Effectively manages limited visibility through strategic exploration
- **Robust Conflict Resolution**: Detects and fixes violations systematically
- **Optimized for Tournament Scoring**: Minimizes both moves and reassignments

This implementation demonstrates a strong understanding of:
- Constraint Satisfaction Problems (CSP)
- Graph algorithms and search techniques
- Handling partial observability in AI agents
- Optimization under competing objectives (completeness, correctness, efficiency)
