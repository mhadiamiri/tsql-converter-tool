import os
import sys
import asyncio
from pathlib import Path
from dotenv import load_dotenv

sys.path.append(os.getcwd())

from lakebridge_sdk.core.client import LakebridgeClient
from lakebridge_sdk.core.orchestrator import MigrationOrchestrator

async def main():
    # 1. Initialize V2 Client
    client = LakebridgeClient(profile="RP")
    
    # 2. Create Session (Dialect discovered by name)
    session = client.new_session(
        dialect_name="mssql", 
        target="databricks",
        output_root="migration_output_v2"
    )
    
    # 3. Run Orchestrator
    orchestrator = MigrationOrchestrator(session)
    
    print("--- Starting Lakebridge SDK V2 (MAF-Native) ---")
    await orchestrator.run_migration(
        input_dir="tsql_input",
        output_dir="migration_output_v2"
    )
    print("--- V2 Migration Finished ---")

if __name__ == "__main__":
    asyncio.run(main())
