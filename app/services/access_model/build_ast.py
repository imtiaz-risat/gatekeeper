from app.services.access_model.document import ModelDoc
from app.services.access_model.model_ast import TypeDef, ModelAST, RelationDef, SubjectKind, PermissionDef

def build(doc:ModelDoc) -> ModelAST:
    types : list[TypeDef] = []

    for t in doc.types:
        
        relations : list[RelationDef] = []
        for r in t.relations:
            
            subjects : list[SubjectKind] = []
            for s in r.subjects:
                if "." in s:
                    parts = s.split(".")
                    subject_def = SubjectKind(parts[0], parts[1])
                else:
                    subject_def = SubjectKind(s, None)
                subjects.append(subject_def)

            relation_def = RelationDef(r.name, subjects)
            relations.append(relation_def)

        permissions : list[PermissionDef] = []
        for p in t.permissions:
            permission_def = PermissionDef(p.name, p.expression)
            permissions.append(permission_def)

        type_def = TypeDef(t.name, relations, permissions)
        types.append(type_def)

    model_ast = ModelAST(types)
    return model_ast
