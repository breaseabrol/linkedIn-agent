from typing import TypedDict

class State(TypedDict):
    topic : str
    draft : str
    feedback : str
    revisions : int
    passed : bool
    notes : str
    decision : str
    post_id: str