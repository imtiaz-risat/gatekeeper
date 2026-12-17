from dataclasses import dataclass

@dataclass
class Name:
    value : str

@dataclass
class SubjectKind:
    name: Name
    relation: Name | None

@dataclass
class RelationDef:
    name : Name
    subjects : list[SubjectKind]

@dataclass
class PermissionDef:
    name : Name
    exp : Expr

type Expr = Ref | AllOf | AnyOf | ButNot | Inherited

@dataclass
class Ref:    # A relation or permission name
    name : Name

@dataclass
class AllOf: # owner and viewer -> left: owner, right: viewer
    left : Expr
    right : Expr

@dataclass
class AnyOf: # owner or editor -> left: owner, right: editor
    left : Expr
    right : Expr

@dataclass
class ButNot: # editor but not banned -> left: editor, right: banned
    left : Expr
    right : Expr

@dataclass
class Inherited:  # inherited permission or relation (folder.view -> via:'folder', name:'view')
    via : Name
    name: Name


@dataclass
class TypeDef:
    name : Name
    relations : list[RelationDef]
    permissions : list[PermissionDef]

@dataclass
class ModelAST:
    types : list[TypeDef]
