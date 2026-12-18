from app.services.access_model.model_ast import ModelAST
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.access_model import Model, ResourceType, ModelRule, Subject, Permission, RuleType
import uuid
from sqlalchemy import select


async def save_model(model_ast : ModelAST, model_src : str, session : AsyncSession):

    # model = Model(source=model_src, tenant_id="1", version_id=get_version_id())
    # for t in model_ast.types:
    #     type = ResourceType(name=t.name, model = model)
    #     for r in t.relations:
    #         model_rule = ModelRule(type=RuleType.RELATION, resource_type=type, name=r.name, model=model)
    #         for s in r.subjects:
    #             s_id = await get_subject_id(s.name, session)
    #             sr_id = await get_rule_id(s.relation, session)
    #             subject = Subject(rule=model_rule, subject_type=s_id, subject_relation=sr_id)
    #     for p in t.permissions:
    #         model_rule = ModelRule(type=RuleType.PERMISSION, resource_type=type, name=r.name, model=model)
    #         # Permission(rule=model_rule, expression=)

    # session.add(model)
    # await session.commit()


    # Model
    model = Model(source=model_src, tenant_id="1", version_id=get_version_id())
    session.add(model)
    await session.flush()

    # Resource Types
    types : dict[str, ResourceType] = {}
    for t in model_ast.types:
        type = ResourceType(name=t.name, model=model)
        types[t.name] = type
        session.add(type)
    await session.flush()
    
    # Model Rules
    rules : dict[str, ModelRule] = {}
    for t in model_ast.types:
        # Relations
        for r in t.relations:
            model_rule = ModelRule(type=RuleType.RELATION, resource_type=types[t.name], name=r.name, model=model)
            rules[r.name] = model_rule
            session.add(rules)
            await session.flush()

        # Permissions
        for r in t.relations:
            model_rule = ModelRule(type=RuleType.PERMISSION, resource_type=types[t.name], name=r.name, model=model)
            rules[r.name] = model_rule
            session.add(rules)
            await session.flush()

    # Subjects
    for t in model_ast.types:
        for r in t.relations:
            for s in r.subjects:
                s_id = await get_resource_type_id(s.name, session)
                sr_id = await get_rule_id(s.relation, session)
                subject = Subject(rule=model_rule, subject_type=s_id, subject_relation=sr_id)



def get_version_id():
    vid = str(uuid.uuid7())
    return vid

async def get_resource_type_id(name : str, session : AsyncSession):
    query = select(ResourceType.id).where(ResourceType.name == name)
    subject = await session.scalars(query)
    s_id = subject.first()
    return s_id

async def get_rule_id(name : str, session : AsyncSession):
    query = select(ModelRule.id).where(ModelRule.name == name)
    subject = await session.scalars(query)
    r_id = subject.first()
    return r_id
