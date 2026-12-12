from __future__ import annotations
from world import Position,init_sim
from camera import update_follow_camera, show_third_person
from movement import move_to
from search_algorithms.dfs import dfs, AgentState

# set up enviroment
controller = init_sim(width=720,height=480)
m = controller.initialization_parameters['gridSize']
last_event = controller.last_event
if last_event is None or not last_event.metadata:
    exit(1)
agent = last_event.metadata["agent"]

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
start_state = AgentState(start_pos, start_rot)

path = dfs(start_state, reachable, m)

#simulate movement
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