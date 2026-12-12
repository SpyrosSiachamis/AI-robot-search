
# AI Robot Search

A Python robotics simulation project exploring classical AI search algorithms for autonomous navigation in indoor environments using [AI2-THOR](https://ai2thor.allenai.org/).

The project currently implements Depth-First Search (DFS) to explore reachable positions, construct a search tree, reconstruct a traversal route, and execute that route inside the simulation.

## Features

- **Environment Exploration:** Retrieves reachable positions from an AI2-THOR environment.
- **Depth-First Search:** Explores the environment using DFS.
- **Search Tree:** Represents explored states through parent-child relationships using an `AgentState` structure.
- **Traversal Reconstruction:** Reconstructs a complete traversal using recursive preorder tree traversal, including backtracking.
- **Movement Execution:** Rotates the agent towards destinations and executes incremental movements.
- **Camera Tracking:** Implements a third-person camera that follows the agent.
- **Dual-Perspective Visualization:** Maintains both first-person and third-person camera feeds using OpenCV.

## Demo

The simulation provides two simultaneous perspectives:

- First-person: The agent's view of the environment.
- Third-person: An external camera following the agent during navigation.

## Project Structure

```text
AI-robot-search/
│
├── main.py
├── world.py
├── camera.py
├── movement.py
├── requirements.txt
│
├── search_algorithms/
│   └── dfs.py
│
└── screenshots/
```

| Module                       | Responsibility                                                            |
| ---------------------------- | ------------------------------------------------------------------------- |
| `main.py`                  | Simulation initialization and orchestration                               |
| `world.py`                 | Environment configuration and position representation                     |
| `camera.py`                | Agent rotation and third-person camera tracking                           |
| `movement.py`              | Incremental movement and destination verification                         |
| `search_algorithms/dfs.py` | DFS implementation, search-tree construction and traversal reconstruction |

## Technologies

- Python
- [AI2-THOR](https://ai2thor.allenai.org/)
- Pydantic
- OpenCV

## Installation

Clone the repository:

```bash
git clone https://github.com/SpyrosSiachamis/AI-robot-search.git

cd AI-robot-search
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Simulation

Start the simulation with:

```bash
python main.py
```

The simulation initializes the AI2-THOR environment, retrieves reachable positions, constructs a DFS search tree, reconstructs the traversal sequence, and executes the resulting movement plan.

## Current Status

The project is under active development.

Current development focuses on:

- Classical search-based navigation.
- Search-tree-driven exploration and traversal.
- Movement execution and simulation accuracy.
- Camera tracking and visualization.

## Future Development

Potential extensions include:

- Additional search algorithms (BFS, Uniform Cost Search and A*).
- Search-tree optimization and redundant movement pruning.
- Improved movement and camera interpolation.
- Visual perception using the agent's camera.
- Autonomous environmental reasoning.
- Integration with AI agents and language models.
