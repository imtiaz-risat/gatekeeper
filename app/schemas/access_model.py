from app.services.access_model.build_ast import ModelAST
from app.services.access_model.errors import ModelIssue
from pydantic import BaseModel

class AccessModelRequest(BaseModel):
    tenant_id : int
    model_src : str

class AccessModelResponse(BaseModel):
    model_ast : ModelAST | None
    model_issues : list[ModelIssue]
    tenant_id : int
