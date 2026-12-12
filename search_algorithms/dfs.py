# from __future__ import annotations

from world import Position
from pydantic.dataclasses import dataclass
from camera import get_target_rotation
from typing import Annotated
from pydantic import Field
from dataclasses import field

@dataclass(frozen=False)
class AgentState():
    position: Position
    rotation: Annotated[float, Field(ge=0, lt=360)]
    parent: AgentState | None = None
    children: list[AgentState] = field(default_factory=list)

# helper function that generates possible neighbour movements for agent
def successors(position: Position, m: float, reachable_positions: set[Position]) -> set[Position]:
    x,z = position # unpack position
    # possible moves in x,z format
    moves = [[-m, 0], [0, -m], [m, 0], [0, m]] 

    neighbours: set[Position] = set()
    for move in moves:
        new_pos: Position = Position(x+move[0], z+move[1])
        if new_pos in reachable_positions:
            neighbours.add(new_pos)
    return neighbours

def goal_test(visited: set[Position], reachable_positions: set[Position]) -> bool:
    return visited == reachable_positions

# helper function that rebuilds the solution path for the agent to move in the simulation
def rebuild_solution(current: AgentState | None) -> list[Position]:
    path: list[Position] = []
    while current is not None:
        path.append(current.position)
        current = current.parent
    path.reverse()
    return path

# preorder traversal to reconstruct full path solution
def preorder_reconstruct(start: AgentState) -> list[Position]:
    path: list[Position] = [start.position]
    def preorder(node: AgentState):
        for child in node.children:
            path.append(child.position)
            preorder(child)
            path.append(node.position)
    preorder(start)
    return path


def dfs(start: AgentState,reachable: set[Position],m: float) -> list[Position] | None:
    frontier: list[AgentState] = [start]
    visited: set[Position] = {start.position}

    while frontier:
        current = frontier.pop()
        
        for successor in successors(current.position, m, reachable):
            if successor not in visited:
                child = AgentState(
                    position=successor, 
                    rotation=get_target_rotation(
                        current.position,
                        successor),
                    parent=current
                )

                # establish tree relationships
                current.children.append(child)

                visited.add(successor)
                frontier.append(child)

    if goal_test(visited, reachable):
        print(f"Visited all {len(visited)} possible positions")
        return preorder_reconstruct(start)
    return None