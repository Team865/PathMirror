from typing import Optional


def flip_side_name(name: str) -> Optional[str]:
    lowered_name = name.lower()

    if(lowered_name.startswith("left")):
        return "Right" + name[4:]
    if(lowered_name.startswith("right")):
        return "Left" + name[5:]
    
    return None