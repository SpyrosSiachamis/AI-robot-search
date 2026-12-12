from typing import NamedTuple
from ai2thor.controller import Controller
import math

def get_camera_pose(agent, height=1.2, distance=2.0):
    pos = agent["position"]
    yaw = math.radians(agent["rotation"]["y"])

    position = {
        "x": pos["x"] - distance * math.sin(yaw),
        "y": pos["y"] + height,
        "z": pos["z"] - distance * math.cos(yaw)
    }

    rotation = {
        "x": 20,
        "y": agent["rotation"]["y"],
        "z": 0
    }

    return position, rotation


def init_sim(width: int, height: int):
    controller = Controller(
        agentMode="default",
        scene="FloorPlan212",
        visibilityDistance=1.5,
        gridSize=0.25,
        snapToGrid=False,
        rotateStepDegrees=90,
        width=width,
        height=height,
        fieldOfView=90
    )

    assert controller.last_event is not None
    agent = controller.last_event.metadata["agent"]
    camera_pos, camera_rot = get_camera_pose(agent)

    controller.step(
        action="AddThirdPartyCamera",
        position=camera_pos,
        rotation=camera_rot,
        fieldOfView=75
    )

    return controller


class Position(NamedTuple):
    x: float
    z: float