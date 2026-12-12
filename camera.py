import math
from world import Position

# calculate camera rotation helper function
def get_target_rotation(current: Position, target: Position) -> float:
    dx = target.x - current.x
    dz = target.z - current.z
    return math.degrees(math.atan2(dx, dz)) % 360

def normalize_rotation(rotation: float) -> float:
    return round(rotation, 4) % 360

# rotate camera function
def rotate_to(controller, target_rotation: float) -> bool:
    current_rotation = normalize_rotation(controller.last_event.metadata["agent"]["rotation"]["y"])

    delta = (target_rotation - current_rotation + 180) % 360 - 180
    if math.isclose(delta, 0, abs_tol=0.001):
        return True

    action = "RotateRight" if delta > 0 else "RotateLeft"

    event = controller.step(
        action=action,
        degrees=abs(delta)
    )

    return event.metadata["lastActionSuccess"]