import json
from Advanced_PY.MyProjectAdvPy.models import Entry
from typing import List
def load_entries(filepath : str) -> List[Entry]:
    """Load entries from a JSON file."""
    try:
        with open(filepath , 'r') as f:
            data = json.load(f)
        return[Entry.from_dict(item)for item in data] # so darek item data ni will be stroed in entry through from_dict
    except FileNotFoundError: # file doesnt exist
        return []
    except (json.JSONDecodeError,KeyError) as e: # if file is not in correct format or key is missing
        raise Exception(f"Failed to load entries from {filepath}: {e}")
    
def save_entries(filepath : str,entries:List[Entry]) -> None: # return type of this func is none
    """Save entries to a JSON file."""
    try:
        with open(filepath,'w') as f:
            json.dump([entry.to_dict() for entry in entries],f,indent=2) # so here we are converting each entry to dict and then dumping it to json file

    except IOError as e: # if there is an error while writing to file
        raise Exception(f"Failed to save entries to {filepath}: {e}")