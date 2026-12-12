from typing import NamedTuple
from ai2thor.controller import Controller

def init_sim():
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
    return controller

# position class
class Position(NamedTuple):
    x: float
    y: float