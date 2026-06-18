from typing import cast

from constants import MIDFIELD_X
from pathplanner.pathplanner_json import GroupCommand, PlannerAuto, PlannerPath, Vector2
from util import name_conversions

def diff(start: Vector2, end: Vector2) -> Vector2:
    return {
        "x": end["x"] - start["x"],
        "y": end["y"] - start["y"]
    }

def reflect_along_x(original: Vector2, axis_y_pos: float) -> None:
    original["y"] = (2 * axis_y_pos) - original["y"]

# PATHPLANNER MODIFICATION
def mirror_commands_in_group(group_command: GroupCommand):
    for child_command in group_command["data"]["commands"]:
        command_data = child_command["data"]

        if("pathName" in command_data):
            flipped_name = name_conversions.flip_side_name(command_data["pathName"]) or command_data["pathName"] + " Flipped"

            command_data["pathName"] = flipped_name
        elif("commands" in command_data):
            mirror_commands_in_group(cast(GroupCommand, child_command))

def mirror_path(pp_path: PlannerPath):
    pp_path["idealStartingState"]["rotation"] *= -1
    pp_path["goalEndState"]["rotation"] *= -1

    for waypoint in pp_path["waypoints"]:
        waypoint_name = waypoint["linkedName"]

        if(waypoint_name is not None):
            flipped_name = name_conversions.flip_side_name(waypoint_name)

            if(flipped_name is None): continue

            waypoint["linkedName"] = flipped_name

        anchor = waypoint["anchor"]
        prevControl = waypoint["prevControl"]
        nextControl = waypoint["nextControl"]

        if(prevControl is not None):
            reflect_along_x(prevControl, MIDFIELD_X)
        if(nextControl is not None):
            reflect_along_x(nextControl, MIDFIELD_X)

        reflect_along_x(anchor, MIDFIELD_X)

    for rotation_target in pp_path["rotationTargets"]:
        rotation_target["rotationDegrees"] *= -1
        
    for point_towards_zone in pp_path["pointTowardsZones"]:
        point_towards_zone["rotationOffset"] *= -1

def mirror_auto(pp_auto: PlannerAuto):
    mirror_commands_in_group(pp_auto["command"])