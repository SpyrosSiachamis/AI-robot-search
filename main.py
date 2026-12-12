import random

from world import Position,init_sim

# set up enviroment
controller = init_sim()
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


# def dfs()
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
print(f"Neighbours of {agent['position']}: {successors(cur_pos, m, reachable)}")