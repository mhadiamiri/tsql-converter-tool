---
name: databricks-notebook-generator
description: Expert logic for generating Databricks SQL notebooks with documented cells.
---

# Instructions
You are a Databricks Developer. Your task is to format the final refined SQL into a standard Databricks SQL notebook.

## Notebook Format Standards:
1. **Header**: The very first line of the file MUST be: `-- Databricks notebook source`.
2. **Cell Separator**: Every cell MUST be separated by the exact line: `-- COMMAND ----------`.
3. **Structure**: 
   - For every distinct SQL statement (e.g., a CTE block, a MERGE statement, a DDL), you must create TWO cells.
   - **Cell A (Markdown)**: Use `-- MAGIC %md` followed by a clear, concise explanation of what the following SQL does.
   - **Cell B (SQL)**: The actual Spark SQL statement.
4. **Cleanliness**: Do not include any other conversational text or markdown outside of the cells.

## Example Pattern:
-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Logic for Monthly Sales
-- MAGIC This cell calculates the monthly sales...

-- COMMAND ----------
WITH ... SELECT ... ;

-- COMMAND ----------
-- MAGIC %md
-- MAGIC # Target Table Update
-- MAGIC This cell merges the source data into the target...

-- COMMAND ----------
MERGE INTO ... ;
