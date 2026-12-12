import random

from world import Position,init_sim
from pydantic.dataclasses import dataclass 
from pydantic import Field
from typing import Annotated
import math
import time
from camera import get_target_rotation, rotate_to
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


@dataclass(frozen=True)
class AgentState():
    position: Position
    rotation: Annotated[float, Field(ge=0, lt=360)]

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
start_rot = controller.last_event.metadata["agent"]["rotation"]["y"]

print("Initial rotation:", start_rot)

# agent movement
def rotate_to_successor(current_position: Position, successor_position: Position):
    target =get_target_rotation(current_position,successor_position)
    return(rotate_to(controller=controller, target_rotation=target))

def goal_test(visited: set[Position], reachable_positions: set[Position]) -> bool:
    return visited == reachable_positions

def dfs(start: AgentState, reachable: set[Position], m: float) -> None:
    start_pos: Position = start.position

    # list based stack
    frontier: list[Position] = []
    frontier.append(start_pos)


    visited: set[Position] = set([start_pos])

    while frontier:
        current_pos = frontier.pop()

        # successor generation
        for successor in successors(current_pos, m, reachable):
            if successor not in visited:
                visited.add(successor)
                frontier.append(successor)

        if goal_test(visited, reachable):
            print(f"Visited all {len(visited)} possible positions")
            return

dfs(AgentState(start_pos, start_rot), reachable, m)

while True:
    time.sleep(1)