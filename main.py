from __future__ import annotations
import random
from dataclasses import field

from world import Position,init_sim
from pydantic.dataclasses import dataclass 
from pydantic import Field
from typing import Annotated
import math
import time
from camera import get_target_rotation, rotate_to, update_follow_camera, show_third_person

from movement import move_smooth, move_to

# set up enviroment
controller = init_sim(width=1280,height=720)
m = controller.initialization_parameters['gridSize']
last_event = controller.last_event
if last_event is None or not last_event.metadata:
    exit(1)
agent = last_event.metadata["agent"]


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


@dataclass(frozen=False)
class AgentState():
    position: Position
    rotation: Annotated[float, Field(ge=0, lt=360)]
    parent: AgentState | None = None
    children: list[AgentState] = field(default_factory=list)

# def dfs()
# grab all possible positions with BFS
positions = controller.step(
    action="GetReachablePositions"
).metadata["actionReturn"]

# generate all reachable positions in the world for the agent
reachable: set[Position] = {
    Position(p["x"], p["z"]) for p in positions
}

start_pos = Position(agent['position']['x'], agent['position']['z'])
assert controller.last_event is not None
start_rot = controller.last_event.metadata["agent"]["rotation"]["y"]

print("Initial rotation:", start_rot)

# agent movement
def rotate_to_successor(current_position: Position, successor_position: Position):
    target =get_target_rotation(current_position,successor_position)
    return(rotate_to(controller=controller, target_rotation=target))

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


def dfs(start: AgentState,reachable: set[Position],m: float) -> AgentState | None:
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
        return start

    return None



start_state = AgentState(start_pos, start_rot)
root = dfs(start_state, reachable, m)
if root is not None:
    path = preorder_reconstruct(root)

#simulation
for i, position in enumerate(path[1:], start=1):

    success = move_to(
        target=position,
        controller=controller,
        steps=5
    )
    update_follow_camera(controller)
    show_third_person(controller)
    
    if not success:
        print(f"Movement failed at step {i}: {position}")
        break

    print(f"Completed {i}/{len(path)-1}")