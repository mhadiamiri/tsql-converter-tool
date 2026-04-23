from databricks.sdk import WorkspaceClient
from .base import BaseValidator

class DatabricksValidator(BaseValidator):
    def __init__(self, workspace_client: WorkspaceClient, warehouse_id: str = None):
        self.w = workspace_client
        self.warehouse_id = warehouse_id

    async def validate(self, sql: str) -> str:
        if not self.warehouse_id:
            warehouses = list(self.w.warehouses.list())
            if not warehouses:
                return "Error: No SQL Warehouses found for validation."
            self.warehouse_id = warehouses[0].id
            
        try:
            self.w.statement_execution.execute_statement(
                statement=f"EXPLAIN {sql}",
                warehouse_id=self.warehouse_id
            )
            return "SUCCESS: SQL syntax is valid for Databricks."
        except Exception as e:
            return f"FAILURE: {str(e)}"
