from typing import NamedTuple
from ai2thor.controller import Controller

def init_sim(width: int, height: int):
    controller = Controller(
        agentMode="default",
        scene="FloorPlan212",
        visibilityDistance=1.5,

        gridSize=0.25,
        snapToGrid=True,
        rotateStepDegrees=90,

        width=width,
        height=height,
        fieldOfView=90
    )
    return controller

# position class
class Position(NamedTuple):
    x: float
    z: float