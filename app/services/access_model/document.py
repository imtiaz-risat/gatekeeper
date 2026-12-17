import json
from dataclasses import dataclass
from .errors import ModelIssue, IssueCode

from pydantic import BaseModel, ConfigDict, ValidationError

class StrictModel(BaseModel):
    model_config=ConfigDict(strict=True, extra="forbid")

class RelationDoc(StrictModel):
    name : str
    subjects : list[str]

class PermissionDoc(StrictModel):
    name : str
    expression : str

class TypeDoc(StrictModel):
    name : str
    relations : list[RelationDoc] = []
    permissions : list[PermissionDoc] = []

class ModelDoc(StrictModel):
    types : list[TypeDoc]


def load_document(source : str) -> tuple[ModelDoc | None, list[ModelIssue]]:
    try:
        data = json.loads(source, object_pairs_hook=reject_duplicates)
    except DuplicateKeyError as e:
        return None, [ModelIssue(IssueCode.DUPLICATE_KEY, f"duplicate key '{e.key}' found")]
    except json.JSONDecodeError as e:
        return None, [ModelIssue(IssueCode.INVALID_JSON, e.msg)]

    try:
        access_model = ModelDoc(**data)
    except ValidationError as e:
        return None, [ModelIssue(IssueCode.INVALID_STRUCTURE, str(e))]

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
