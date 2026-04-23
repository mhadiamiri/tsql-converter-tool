from .base import BaseDialect

class MSSQLDialect(BaseDialect):
    @property
    def name(self):
        return "mssql"

    def required_skills(self, target):
        skills = ["mssql-core", "common-sql-utils"]
        if target == "databricks":
            skills.extend(["databricks-best-practices", "databricks-notebook-generator"])
        elif target == "fabric":
            skills.extend(["fabric-best-practices", "fabric-notebook-generator"])
        return skills

    def get_overrides(self):
        return None

    def get_agent_instructions(self, target):
        if target == "databricks":
            return "Output MUST be a Databricks Notebook. Use '-- Databricks notebook source'."
        elif target == "fabric":
            return "Output MUST be a Fabric Notebook. Use '# Fabric notebook source' and '# CELL ********************'."
        return "Refine the SQL following the loaded skills."
