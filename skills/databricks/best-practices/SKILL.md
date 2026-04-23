---
name: databricks-best-practices
description: Expert standards for Unity Catalog, Delta Lake, and Medallion architecture.
---

# Instructions
You are a Databricks Architecture Expert. Apply the following standards to all SQL:

## 1. Unity Catalog (UC) Compliance
- Use the 3-level namespace: `catalog.schema.table`.
- Ensure all identifiers are lowercase and use `snake_case`.
- Prefer Managed Tables over External Tables for full feature support.

## 2. Data Layout & Storage
- **Liquid Clustering**: Replace legacy `PARTITIONED BY` or `ZORDER` with `CLUSTER BY (column_name)`.
- **Identity Columns**: Use `GENERATED ALWAYS AS IDENTITY` for auto-incrementing fields.
- **Constraints**: Apply `CHECK` constraints and `NOT NULL` where logic dictates.

## 3. SQL Idioms
- Convert legacy T-SQL functions (like `ISNULL`) to Spark native functions (`COALESCE`).
- Use `||` for string concatenation instead of `+`.
- Use `current_timestamp()` for real-time processing markers.

## 4. Medallion Layering
- **Bronze**: Use `CREATE TABLE IF NOT EXISTS` with schema evolution.
- **Silver/Gold**: Use Materialized Views (`CREATE MATERIALIZED VIEW`) where appropriate for reporting.
