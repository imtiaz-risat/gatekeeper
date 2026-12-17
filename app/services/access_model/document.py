import json
from dataclasses import dataclass

@dataclass
class RelationDoc():
    name : str
    subjects : list[str]

@dataclass
class PermissionDoc():
    name : str
    expression : str

@dataclass
class TypeDoc():
    name : str
    relations : list[RelationDoc]
    permissions : list[PermissionDoc]

@dataclass
class ModelDoc():
    types : list[TypeDoc]

@dataclass
class Loc():
    path : str
    line : int
    col : int

@dataclass
class ModelIssue():
    code : str
    message : str | None = None
    pos : Loc | None = None


def load_document(source : str) -> tuple[ModelDoc | None, list[ModelIssue]]:
    try:
        data = json.loads(source, object_pairs_hook=reject_duplicates)
    except DuplicateKeyError as e:
        return None, [ModelIssue("DUPLICATE_KEY", f"duplicate key '{e.key}' found")]
    except json.JSONDecodeError as e:
        return None, [ModelIssue("INVALID_JSON", e.msg)]

    try:
        access_model = ModelDoc(**data)
    except:
        return None, [ModelIssue("VALIDATION_ERROR", e.msg)]

    return access_model, []


class DuplicateKeyError(Exception):
    def __init__(self, key : str) -> None:
        self.key = key

def reject_duplicates(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise DuplicateKeyError(key)
        obj[key] = value
    return obj
