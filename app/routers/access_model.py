from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.services.access_model.document import load_document
from app.services.access_model.build_ast import build
from app.schemas.access_model import AccessModelRequest, AccessModelResponse
from app.services.access_model.save_model import save_model

router = APIRouter(prefix="/model")

@router.post("/create")
async def create_model(model_schema : AccessModelRequest, session : AsyncSession = Depends(get_db)) -> AccessModelResponse:
    model_doc, model_issues = load_document(model_schema.model_src)
    
    if model_issues:
        return AccessModelResponse(model_ast=None, model_issues=model_issues, tenant_id=model_schema.tenant_id)
    
    model_ast = build(model_doc)
    await save_model(model_ast, model_schema.model_src, session)
    return AccessModelResponse(model_ast=model_ast, model_issues=model_issues, tenant_id=model_schema.tenant_id)


