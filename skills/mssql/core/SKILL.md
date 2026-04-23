---
name: mssql-core
description: Core rules for fixing T-SQL specific artifacts.
---
# Instructions
- Move TOP clauses to LIMIT at the end of the query.
- Convert IDENTITY to GENERATED ALWAYS AS IDENTITY.

## Validation
- CRITICAL: You MUST use the 'validate_sql' tool (if available) to verify that your final SQL is syntactically correct for Spark SQL before finishing.
