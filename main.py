from ai2thor.controller import Controller
import random
from dataclasses import dataclass
from typing import NamedTuple

# set up enviroment
controller = Controller(
    agentMode="default",
    scene="FloorPlan212",
    visibilityDistance=1.5,

    gridSize=0.25,
    snapToGrid=True,
    rotateStepDegrees=90,

    width=720,
    height=720,
    fieldOfView=90
)
last_event = controller.last_event
if last_event is None or not last_event.metadata:
    exit(1)
agent = last_event.metadata["agent"]

# position class
class Position(NamedTuple):
    x: float
    y: float

# helper function that generates possible neighbour movements for agent
def successors(position: Position) -> set[Position]:
    x,z = position # unpack position
    m = controller.initialization_parameters['gridSize']
    print(m)
    # possible moves in x,z format
    moves = [[-m, 0], [0, -m], [m, 0], [0, m]] 

    neighbours: set[Position] = set()
    for move in moves:
        new_pos: Position = Position(x+move[0], z+move[1])
        neighbours.add(new_pos) if new_pos in reachable else None
    return neighbours

# grab all possible positions with BFS
positions = controller.step(
    action="GetReachablePositions"
).metadata["actionReturn"]

# generate all reachable positions in the world for the agent
reachable: set[Position] = {
    Position(p["x"], p["z"]) for p in positions
}

print("Possible World Positions: ")
for position in reachable:
    print(position)
cur_pos = Position(agent['position']['x'], agent['position']['z'])
print(f"Neighbours of {agent['position']}: {successors(cur_pos)}")