from __future__ import annotations
from typing import Literal, Optional, TypedDict

class Vector2(TypedDict):
    x: float
    y: float

class Waypoint(TypedDict):
    anchor: Vector2
    prevControl: Optional[Vector2]
    nextControl: Optional[Vector2]
    isLocked: bool
    linkedName: Optional[str]

class NamedCommandData(TypedDict):
    name: str

class GroupCommandData(TypedDict):
    commands: list[Command]

class WaitCommandData(TypedDict):
    waitTime: float

class PathCommandData(TypedDict):
    pathName: str

class NamedCommand(TypedDict):
    type: Literal["named"]
    data: NamedCommandData
    
class SequentialCommand(TypedDict):
    type: Literal["sequential"]
    data: GroupCommandData
    
class ParallelCommand(TypedDict):
    type: Literal["parallel"]
    data: GroupCommandData
    
class DeadlineCommand(TypedDict):
    type: Literal["deadline"]
    data: GroupCommandData
    
class RaceCommand(TypedDict):
    type: Literal["race"]
    data: GroupCommandData

class WaitCommand(TypedDict):
    type: Literal["wait"]
    data: WaitCommandData

class PathCommand(TypedDict):
    type: Literal["path"]
    data: PathCommandData

type GroupCommand = SequentialCommand | ParallelCommand | DeadlineCommand | RaceCommand
type ActionCommand = NamedCommand | GroupCommand | PathCommand
type Command = ActionCommand | WaitCommand

class EventMarker(TypedDict):
    name: str
    waypointRelativePos: float
    endWaypointRelativePos: Optional[float]
    command: Optional[ActionCommand]

class RotationTarget(TypedDict):
    waypointRelativePos: float
    rotationDegrees: float

class PointTowardsZone(TypedDict):
    name: str
    fieldPosition: Vector2
    rotationOffset: float
    minWaypointRelativePos: float
    maxWaypointRelativePos: float

class Constraints(TypedDict):
    maxVelocity: float
    maxAcceleration: float
    maxAngularVelocity: float
    maxAngularAcceleration: float
    nominalVoltage: float
    unlimited: bool

class ConstraintZone(TypedDict):
    name: str
    minWaypointRelativePos: float
    maxWaypointRelativePos: float
    constraints: Constraints

class PathState(TypedDict):
    velocity: float
    rotation: float

class PlannerPath(TypedDict):
    version: str
    folder: Optional[str]

    waypoints: list[Waypoint]
    eventMarkers: list[EventMarker]
    rotationTargets: list[RotationTarget]
    pointTowardsZones: list[PointTowardsZone]
    
    idealStartingState: PathState
    goalEndState: PathState

    globalConstraints: Constraints
    useDefaultConstraints: bool
    constraintZones: list[ConstraintZone]

class PlannerAuto(TypedDict):
    version: str
    folder: Optional[str]

    command: SequentialCommand
    resetOdom: bool
    choreoAuto: bool