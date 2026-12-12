from __future__ import annotations

from world import Position
from camera import get_target_rotation, rotate_to, update_follow_camera
import math
import time
import cv2

def move_smooth(controller, distance, steps=25, delay=0.01):
    if steps <= 0:
        raise ValueError("Steps must be positive")
    increment = distance / steps
    for _ in range(steps):
        # Move agent
        event = controller.step(
            action="MoveAhead",
            moveMagnitude=increment
        )
        if not event.metadata["lastActionSuccess"]:
            return False

        # Update third-person camera
        event = update_follow_camera(controller)

        # Retrieve latest camera frame
        frame = event.third_party_camera_frames[0]

        # Display camera feed
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        cv2.imshow("Atlas - Third Person", frame)
        cv2.waitKey(1)

        time.sleep(delay)
    return True

def move_to(target: Position, controller, steps=5):

    current = controller.last_event.metadata["agent"]

    current_pos = Position(
        current["position"]["x"],
        current["position"]["z"]
    )

    target_rotation = get_target_rotation(
        current_pos,
        target
    )

    # Rotate towards destination
    if not rotate_to(controller, target_rotation):
        return False

    # Calculate distance to destination
    distance = math.hypot(
        target.x - current_pos.x,
        target.z - current_pos.z
    )

    # Execute gradual movement
    if not move_smooth(controller, distance, steps):
        return False

    # Verify destination
    actual = controller.last_event.metadata["agent"]["position"]

    error = math.hypot(
        target.x - actual["x"],
        target.z - actual["z"]
    )

    return error < 0.03