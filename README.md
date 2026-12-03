# AI Classical Algorithms — Search, Game Playing & Constraint Satisfaction (CSP)

From-scratch Python implementation, with zero external AI libraries, of core symbolic artificial intelligence algorithms inspired by *Artificial Intelligence: A Modern Approach* (Stuart Russell & Peter Norvig).

The goal of this project is to build a clean, modular architecture capable of solving state-space search problems, adversarial decision-making, and constraint satisfaction problems.

---

## Key Features

### 1. Classical Search (Uninformed & Informed)
* **Uninformed Exploration:** Breadth-First Search (**BFS**), Depth-First Search (**DFS**), and Uniform Cost Search (**UCS**).
* **Heuristic-Guided Search:** **Greedy Best-First Search** and **A\*** using admissible heuristics ($f(n) = g(n) + h(n)$).
* **Application:** Optimal pathfinding on grids and weighted graphs.

### 2. Adversarial Search (Game Theory)
* **Algorithms:** **Minimax** optimized with **Alpha-Beta ($\alpha$-$\beta$) Pruning**.
* **Evaluation:** Depth-limited heuristic evaluation scoring alignment opportunities and positional board control.
* **Application:** Autonomous AI agent for **Tic Tac Toe** and **Connect Four** ($6 \times 7$).

### 3. Constraint Satisfaction Engine (CSP)
* **Generic Solver:** Domain-independent $(X, D, C)$ problem formulation.
* **Propagation & Search:** **Backtracking Search** 
* **Heuristics:** Variable ordering via **MRV** (*Minimum Remaining Values*) and value ordering via **LCV** (*Least Constraining Value*).
* **Applications:** Map coloring and **$9 \times 9$ Sudoku** solver validated up to **Extreme** difficulty.

---

## Demonstrations & Results

### Sudoku Solver (Extreme Difficulty — 21 Given Clues)
The CSP engine solves highly constrained puzzles :

![Extreme Sudoku Solution](assets/sudoku_extreme.png)

### Pathfinding (A*) & Connect Four (Alpha-Beta)
![A* and Connect Four Demo](assets/games_example.png)

---

