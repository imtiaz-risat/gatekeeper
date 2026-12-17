from dataclasses import dataclass
from enum import Enum

class IssueCode(Enum):
    DUPLICATE_KEY = "DUPLICATE_KEY"
    INVALID_JSON = "INVALID_JSON"
    INVALID_STRUCTURE = "INVALID_STRUCTURE"

@dataclass
class ModelIssue:
    code : IssueCode
    message : str