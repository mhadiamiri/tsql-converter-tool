import os
from databricks.sdk import WorkspaceClient

class AuthContext:
    """Manages Databricks authentication, token injection, and resource discovery."""
    
    def __init__(self, profile=None, host=None, token=None):
        self.client = WorkspaceClient(profile=profile, host=host, token=token)
        self.host = self.client.config.host
        self._warehouse_id = None
        
    def get_env_vars(self):
        """Returns environment variables required for Lakebridge subprocesses."""
        headers = self.client.config.authenticate()
        auth_header = headers.get("Authorization", "")
        token = auth_header.replace("Bearer ", "") if "Bearer " in auth_header else ""
        
        return {
            "DATABRICKS_HOST": self.host,
            "DATABRICKS_TOKEN": token,
            "DATABRICKS_AUTH_TYPE": "pat"
        }

    def get_warehouse_id(self):
        """Discovers the first available SQL Warehouse if not set in ENV."""
        if self._warehouse_id:
            return self._warehouse_id
            
        env_id = os.getenv("DATABRICKS_WAREHOUSE_ID")
        if env_id:
            self._warehouse_id = env_id
            return env_id
            
        print("  [SDK] DATABRICKS_WAREHOUSE_ID not set. Auto-discovering...")
        warehouses = list(self.client.warehouses.list())
        if not warehouses:
            raise Exception("Auto-discovery failed: No SQL Warehouses found in the workspace.")
        
        self._warehouse_id = warehouses[0].id
        print(f"  [SDK] Auto-discovered Warehouse: {warehouses[0].name} ({self._warehouse_id})")
        return self._warehouse_id
