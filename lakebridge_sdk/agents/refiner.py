import os
import json
import re
import logging
from pathlib import Path
from agent_framework import Agent, SkillsProvider
from .prompts import SYSTEM_PROMPT_TEMPLATE
from ..services.toolbox import AgentToolbox
from ..services.validators.databricks import DatabricksValidator
from ..services.validators.fabric import FabricValidator

logger = logging.getLogger(__name__)

class SQLRefiner:
    """Coordinator that uses MAF Agent and modular services to refine SQL."""
    
    def __init__(self, workspace_client, target="databricks", warehouse_id=None, skills_root="skills"):
        self.w = workspace_client
        self.skills_root = Path(skills_root)
        self.target = target
        
        if target == "databricks":
            self.validator = DatabricksValidator(self.w, warehouse_id=warehouse_id)
        else:
            self.validator = FabricValidator()

        self.toolbox = AgentToolbox(self.validator)
        self.skills_provider = SkillsProvider(skill_paths=str(self.skills_root))

    async def refine_async(self, file_path, session_context, engine):
        logger.info(f"Refining {Path(file_path).name} via MAF Agent...")
        
        with open(file_path, "r") as f:
            sql = f.read()

        # 1. Prepare Target-Aware Prompt
        markers = session_context.get("markers", [])
        markers_str = " or ".join(markers)
        analysis_instr = f"Scan the input SQL for markers like {markers_str}."
        
        # Define the strict workflow based on target
        if self.target == "databricks":
            target_workflow = "1. Refine SQL -> 2. Call validate_sql -> 3. Format as Databricks Notebook."
        else:
            target_workflow = "1. Refine SQL -> 2. Call validate_sql -> 3. Format as Fabric Notebook."

        full_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            skills_list="{skills}", 
            analysis_instruction=analysis_instr,
            target_workflow=target_workflow
        )

        # 2. Create MAF Agent
        agent = Agent(
            client=engine.get_client(),
            instructions=full_prompt,
            name="LakebridgeMigrator",
            tools=self.toolbox.get_tools(),
            context_providers=[self.skills_provider]
        )

        # 3. Run Agentic Loop
        response = await agent.run(f"Please refine this transpiled SQL:\n\n{sql}")
        raw_response = response.text

        # 4. Parse & Split Result
        return self._save_results(file_path, raw_response)

    def _save_results(self, file_path, raw_response):
        json_match = re.search(r'(\{.*\})', raw_response, re.DOTALL)
        if json_match:
            try:
                data = json.loads(json_match.group(1))
                clean_sql = data.get("sql", "-- Error")
                change_log = data.get("log", "No log.")
                
                with open(file_path, "w") as f: f.write(clean_sql)
                
                log_path = Path(file_path).with_suffix(".log.md")
                with open(log_path, "w") as f:
                    f.write(f"# Migration Log: {Path(file_path).name}\n\n{change_log}")
                
                logger.info(f"Successfully refined and split results for {Path(file_path).name}")
                return clean_sql
            except Exception as e:
                logger.warning(f"Failed to parse JSON for {Path(file_path).name}: {e}")
        
        with open(file_path, "w") as f: f.write(raw_response)
        return raw_response
