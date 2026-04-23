import os
import subprocess
import asyncio
import logging
from pathlib import Path
from .workspace import WorkspaceManager
from ..agents.refiner import SQLRefiner
from ..engines.anthropic import AnthropicEngine

logger = logging.getLogger(__name__)

class TranspilationSession:
    def __init__(self, auth_context, dialect, target, output_root):
        self.auth = auth_context
        self.dialect = dialect
        self.target = target
        self.workspace = WorkspaceManager(output_root)
        self.engine = AnthropicEngine()
        self.refiner = SQLRefiner(
            workspace_client=self.auth.client,
            target=self.target
        )

    def transpile_file(self, input_file):
        env = os.environ.copy()
        env.update(self.auth.get_env_vars())
        
        raw_output_dir = self.workspace.raw_dir
        cmd = [
            "databricks", "labs", "lakebridge", "transpile",
            "--source-dialect", self.dialect.name,
            "--input-source", str(input_file),
            "--output-folder", str(raw_output_dir),
            "--skip-validation", "true"
        ]

        logger.debug(f"Transpiling {input_file}...")
        subprocess.run(cmd, env=env, capture_output=True, text=True)
        return self.workspace.get_raw_path(Path(input_file).name)

    async def process_file_async(self, input_file):
        # 1. Transpile
        raw_path = await asyncio.to_thread(self.transpile_file, input_file)
        
        # 2. Prepare
        filename = Path(input_file).name
        final_path = self.workspace.prepare_for_refinement(filename)
        
        # 3. Refine
        context = self.get_agent_context()
        return await self.refiner.refine_async(final_path, context, self.engine)

    def get_agent_context(self):
        return {
            "dialect": self.dialect.name,
            "target": self.target,
            "markers": self.dialect.markers,
            "required_skills": self.dialect.required_skills(self.target)
        }
