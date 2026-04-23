from typing import Annotated
from pydantic import Field
from agent_framework import tool
from .validators.base import BaseValidator

class AgentToolbox:
    """Registry of tools for the Microsoft Agent Framework."""
    
    def __init__(self, validator: BaseValidator):
        self.validator = validator

    def get_tools(self):
        @tool(name="validate_sql", description="Verifies the syntax of Spark SQL queries.")
        async def validate_sql(
            sql: Annotated[str, Field(description="The Spark SQL query to validate")]
        ) -> str:
            return await self.validator.validate(sql)

        return [validate_sql]
