# Design Note

Sets the rules onces as an Access Model.
Writes the relationships.
Asks access questions.

## Access Model

How user write their access model:

Tenant ID
Resource types
List of relations of each resource type
List of permissions of each resource type

```
type user {}

type team {
    relation owner : user
    relation member : user | team.member
}

type document {
    relation folder : folder
    relation owner : user
    relation editor : user | team.member
    relation viewer : user | team.member
    relation banned : user
    permission edit : (onwer or editor) but not banned
    permission view : (edit or viewer or folder.view) but not banned
    permission delete : owner
}

type folder {
    relation parent : folder
    relation owner : user
    relation viewer : user | team.member
    permission view: owner or viewer or parent.view
}

```

Syntax rules:
- `|` separates the allowed subject types of a relation
- `type.relation` is a group subject in relation, e.g. `team.member`
- `relation.name` is an inherited access, e.g. `parent.view`


## Data Model

### Tenants
- id
- display_name

Examples:
{id: 'ncdsu7b', display_name:'imtiaz'}

### Models
- id
- tenant_id (FK)
- source
- version_id

Examples:
{id: '0001', tenant_id:'default', source:"type user{}\ntype document{ ... }"}
{id: '0004', tenant_id:'b8sfk3p', source:"type user{}\ntype document{ ... }"}


Note: Before saving a model and its data, a step by step pipeline to check and verify the syntax, naming, type checks, duplicate checks, unknown relation/permission checks, invalid expression checks, loop checks.

### Resource Types

- id
- name
- model_id

### Model Rules
(relations or permissions)

- id
- type ('relations' or 'permissions')
- resource_type (resource_id)
- name
- model_id

### Relations

- id
- rule_id
- subject : resource_type
- subject_relation : relation


### Permissions

- id
- rule_id
expression: json

view = (A or B) and C

```
{   
    "type" : "expression"
    "op" : "AND"
    left : {
        "type" : "expression"
        "op": "OR"
        "left" : {
            "type" : "value"
            "value" : "A"
        }
        "right" : {
            "type" : "value"
            "value" : "B"
        }
    }
    right : {
        "type" : "relation"
        "value" : "C" 
    }
}
```


### Relationships
- id
- model_id (FK)
- resouce_type
- resouce_id
- relation / rule_id
- subject_type
- subject_id
- subject_relation (for group subjects)

Examples:

doc:1.edit.team:5 
-> {resource_type='doc', relation:'edit', subject_type:'team', subject_id:'5', subject_relation:'member'}

user:9.member.team:5
-> {resource_type='team', relation:'member', subject_type:'user', subject_id:'9', subject_relation:null}


## How the Relationships get stored
On write relationships:
Each relationship has: resource type, resource ID, relation, subject type, subject ID, and subject relation(set only for group subjects).
For each relationship, it is checked with the stored rule (the resource type must exist, the relation must exist on it, and the subject kind must be allowed for that relation)


## How check and list will work

/check

INPUT: resource_id, permission or relation, subject, model_version, depth_limit

1. check the rows for relationship and permissions with resource_id in relationships table
2. No rows found -> DENIED
3. If relationship found, check if the subject matches. If it is a group subject, check for the subject with subject_relation.
4. If permission found, verify the subject satisfies the expression (rule). Checks for permission/relation with the subject and resource_type from the expression and returns a boolean value.
5. As it will be a recursive process, keep a depth_count and stop at depth limit, don't return Error, another path may have an answer. If no answer(ALLOWED/DENIED) after checking all paths, return an Error.

OUTPUT: ALLOWED, DENIED, DEPTH_ERROR


/list

INPUT: resource_type, permission or relation, subject

1. check the rows for relations and permission with resource_type
2. For if row, check if the input subject has access check(resource_id, permission, subject)
3. Return thr list of resource_id that returns ALLOWED from step 2.

OUTPUT: list of resource_ids

## Handle loops and depth

For recursive calls, we keep a depth count (on checking)
For loops, we keep a visited list (on saving)


## Folder structure
|- app/
    |- db/
    |- models/
    |- routers/
        |- tanent.py
        |- model.py
        |- relationship.py
        |- access.py
    |- schemas/
    |- services/
        |- access_model.py
        |- check_access.py
        |- list_access.py
    |- repository/
|- main.py
|- config.py
|- alembic/
|- tests/
|- docs/



## Libraries I choose
fastAPI - as per requirement
pydantic - request/response validation
postgres - database
sqlalchemy - db query opertions
alembic - db migrations
