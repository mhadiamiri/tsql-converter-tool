# Lakebridge SDK

An agentic, modular migration engine built to transpile legacy SQL (e.g., T-SQL) to modern cloud targets (Databricks, Microsoft Fabric) with automated refinement and validation using the **Microsoft Agent Framework**.

## 🏗️ Project Structure

```text
.
├── lakebridge_sdk/             # Core SDK Logic
│   ├── core/                   # Orchestration, Session, & Workspace management
│   ├── services/               # Modular Tools & Validators (Target-specific)
│   │   └── validators/         # Platform-specific syntax checkers
│   ├── agents/                 # Microsoft Agent Framework implementation
│   ├── engines/                # LLM Adapters (Anthropic, etc.)
│   ├── dialects/               # Source Dialect definitions (MSSQL, etc.)
│   └── utils/                  # Manifest & Hashing utilities
├── skills/                     # Modular Agent Expertise (SKILL.md)
│   ├── common/                 # Global SQL rules
│   ├── databricks/             # Databricks-specific expertise
│   ├── fabric/                 # Fabric-specific expertise
│   └── mssql/                  # T-SQL core expertise
├── migration_manifest.db       # SQLite state (Resiliency & Hashing)
├── test_sdk_integration.py     # Functional entry point
└── current_todo.md             # Pending features
```

## 🚀 How to Run

1. **Environment Setup**:
   Copy `.env.template` to `.env` and fill in your credentials:
   ```bash
   ANTHROPIC_API_KEY=sk-ant-...
   DATABRICKS_WAREHOUSE_ID=... # Optional (Auto-discovery will use 1st found)
   MAX_CONCURRENCY=2           # Control LLM quota usage
   ```

2. **Install Dependencies**:
   ```bash
   uv sync
   ```

3. **Run a Migration**:
   ```bash
   uv run test_sdk_integration.py
   ```

## ➕ Extending the SDK

### 1. Adding a New Dialect (Source System)
To add a new source (e.g., Oracle), follow these steps:

1.  **Create the Dialect Class**: Add `lakebridge_sdk/dialects/oracle.py` inheriting from `BaseDialect`.
    ```python
    class OracleDialect(BaseDialect):
        @property
        def name(self): return "oracle"
        
        def required_skills(self, target):
            return ["oracle-core", "common-sql-utils", f"{target}-best-practices"]
            
        def get_overrides(self): return None # Optional JSON rules
        
        def get_agent_instructions(self, target):
            return f"Convert Oracle PL/SQL to {target} Spark SQL."
    ```
2.  **Register the Dialect**: In `lakebridge_sdk/core/client.py`, add it to the `DialectFactory._dialects` dictionary.
3.  **Create Skills**: Add the corresponding `skills/oracle/core/SKILL.md` instructions.

### 2. Adding a New Target (Cloud Platform)
To support a new cloud (e.g., Snowflake as a target):

1.  **Implement Validator**: Create `lakebridge_sdk/services/validators/snowflake.py` implementing `BaseValidator`. Use the target's SDK to run a "dry-run" or "explain".
2.  **Update Refiner**: In `lakebridge_sdk/agents/refiner.py`, update the `__init__` to instantiate your new validator when `target="snowflake"`.
3.  **Target Workflow**: Add the specific workflow steps (e.g., *"1. Fix -> 2. Validate -> 3. Format"*) to the `refine_async` method.

### 3. Adding a New Orchestrator
You can build custom migration flows by driving the `TranspilationSession` directly.

**Example: Sequential Orchestrator**
```python
async def run_sequential(session, files):
    for f in files:
        # Atomic unit of work (Transpile + Refine + Validate)
        await session.process_file_async(f)
        print(f"Finished {f.name}")
```

**Example: Event-Driven (Triggered)**
```python
class MyCustomOrchestrator:
    async def on_file_uploaded(self, path):
        # The session handles all logic, you just handle the 'when'
        await self.session.process_file_async(path)
```

### 4. Adding a New Skill (Agent Expertise)
This is the "Brain" of the SDK.
1.  **Create Folder**: Add a directory in `skills/` (e.g., `skills/common/naming-conventions/`).
2.  **Write SKILL.md**: Add frontmatter (`name`, `description`) and plain-English instructions.
3.  **Discovery**: Any dialect that lists this skill name in `required_skills` will automatically trigger the agent to load and follow these instructions at runtime.

## 🛡️ Key Features
- **Self-Healing**: The agent automatically validates SQL via `EXPLAIN` on the target warehouse and self-corrects on failure.
- **Smart Hashing**: SQLite tracks file and configuration hashes. If you change a skill, the SDK detects the change and re-runs the refinement automatically.
- **Controlled Concurrency**: Configurable `MAX_CONCURRENCY` to protect your LLM quotas.
- **Clean Artifacts**: Automatically separates clean SQL code from detailed migration logs (`.log.md`).

## 🗺️ Roadmap & Pending Tasks
- [ ] **Dockerized SQL Verifier**: Decouple validation from cloud endpoints. Implement `DockerSparkValidator` to run syntax checks via local Spark containers.
- [ ] **SSIS Migrator Integration**: Merge the legacy SSIS migrator into the SDK as a first-class `SSISDialect`.
- [ ] **Fabric Validator**: Implement real API connectivity to Fabric SQL Endpoints.
- [ ] **Fabric Notebook Parity**: Verify formatter against live Fabric exported source files.
- [ ] **Multi-Agent Specialization**: Split "Refiner" into `LogicFixer` and `PerformanceExpert`.
- [ ] **Config Hash Granularity**: Optimize hashing to trigger re-runs only for relevant skill updates.
- [ ] **Unified CLI**: Build a click-based CLI tool: `lakebridge-sdk migrate`.
