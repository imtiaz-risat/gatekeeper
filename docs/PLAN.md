# Plan Doc

## Tasks Distribution

| Tasks | capability IDs | Estimated Effort | Cumulative Effort |
| --- | --- | --- | --- |
| Setup FastAPI, postgres db, alembic, health endpoints |  C6.1, C6.4, C6.5, C6.6  | 1.5 hours | 1.5 hours|
| Initial database design: tenants, models, relations, permissions, relationships |  C1  | 1.5 hours | 3 hours |
| Access Model validation pipeline and error listing | C1.6 | 8 hours | 11 hours |
| Access Model loop checks | C1.5 | 4 hours | 15 hours |
| Access Model to Resource and Rules Table | C1.1, C1.2, C1.3, C1.4 |  6 hours | 21 hours |
| Relationship validations and creation |  C2.1, C2.2, C2.3, C2.4  | 8 hours | 29 hours |
| Check access for resources |  C3.1  | 6 hours | 35 hours |
| Read/Delete relationship by filter |  C2.5, C2.6  | 2 hours | 37 hours | 
| Verify model/version changes work correctly for access questions and reads |  C2.6, C2.7, C2.8, C1.7  | 2 hours | 39 hours |
| Handle depth limit for access check |  C3.1  | 4 hours | 43 hours |
| List resources with access |  C3.4  | 4 hours | 47 hoours |
| Bulk Check with 100 checks |  C3.2  | 3 hours | 50 hours |
| Explain Tree display of a permission path |  C3.3  | 4 hours | 54 hours |
| Tanent creation, list and delete |  C4.1, C4.2, C4.3  | 2 hours | 56 hours |
| Setup API Key authentication |  C5.1  | 1 hours | 57 hours |
| Set safe errors and input limits for request body and access model |  C5.2, C5.3  | 3 hours | 60 hours |
| Request ID creation |  C6.2  | 1 hours | 61 hours |
| Add logging for each requests |  C6.3  | 1 hours | 62 hours |
| Loadtest the app |  C3.5  | 6 hours | 68 hours |
| Speed optimization | C3.5| 8 hours | 76 hours |


## Progress Demos:
1. Tenant and Access Model setup > Day 3 
2. Relationship creation and access checks > Day 5
3. List, Bulk Check, Explain Tree > Day 7
4. Tanent management and API Key auth > Day 8
5. Logging and load test results > Day 9
6. Speed optimization > Day 10
