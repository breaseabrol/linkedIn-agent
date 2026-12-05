from typing import TypedDict

class state(TypedDict):
    topic : str
    draft : str
    feedback : str
    revisions : int
    passed : bool
    notes : str