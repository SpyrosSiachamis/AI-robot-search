from __future__ import annotations

from world import Position,init_sim
from camera import get_target_rotation, rotate_to, update_follow_camera, show_third_person

from movement import move_smooth, move_to
from search_algorithms.dfs import dfs, AgentState
# set up enviroment
controller = init_sim(width=1280,height=720)
m = controller.initialization_parameters['gridSize']
last_event = controller.last_event
if last_event is None or not last_event.metadata:
    exit(1)
agent = last_event.metadata["agent"]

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

start_state = AgentState(start_pos, start_rot)
path = dfs(start_state, reachable, m)
#simulation
if path:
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