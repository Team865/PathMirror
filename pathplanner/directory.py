from pathlib import Path
from typing import Optional


def get_pathplanner_dir(root_dir: Path) -> Optional[Path]:
    if(root_dir.name == "pathplanner"): return root_dir # root_dir is the pathplanner directory
    if(root_dir.name == "deploy"): # root_dir is the deploy directory
        for path in root_dir.glob("pathplanner"):
            if(path.is_dir()): return path

    # root_dir is some directory in the robot project or is the robot project itself
    for path in root_dir.glob("**/deploy/pathplanner"):
        if(path.is_dir()): return path
                
    return None