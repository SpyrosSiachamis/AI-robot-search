import cv2
import math
from world import Position, get_camera_pose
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

# smooth versions

def rotate_smooth(controller, target_rotation, step=5):

    while True:
        current = controller.last_event.metadata["agent"]["rotation"]["y"]

        delta = (target_rotation - current + 180) % 360 - 180

        if abs(delta) < 0.5:
            return True

        degrees = min(abs(delta), step)

        action = "RotateRight" if delta > 0 else "RotateLeft"

        event = controller.step(
            action=action,
            degrees=degrees
        )

        if not event.metadata["lastActionSuccess"]:
            return False

def update_follow_camera(controller):
    agent = controller.last_event.metadata["agent"]

    position, rotation = get_camera_pose(agent)

    return controller.step(
        action="UpdateThirdPartyCamera",
        thirdPartyCameraId=0,
        position=position,
        rotation=rotation
    )


def show_third_person(controller):
    frame = controller.last_event.third_party_camera_frames[0]

    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    cv2.imshow("Atlas - Third Person", frame)
    cv2.waitKey(1)