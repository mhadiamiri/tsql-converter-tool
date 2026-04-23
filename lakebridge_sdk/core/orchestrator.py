import asyncio
import os
import shutil
import logging
from pathlib import Path
from .session import TranspilationSession
from ..utils.manifest import MigrationManifest

logger = logging.getLogger(__name__)

class MigrationOrchestrator:
    def __init__(self, session: TranspilationSession):
        self.session = session
        self.manifest = MigrationManifest()
        self.max_concurrency = int(os.getenv("MAX_CONCURRENCY", "2"))
        self.semaphore = asyncio.Semaphore(self.max_concurrency)

    async def run_migration(self, input_dir, output_dir):
        all_files = list(Path(input_dir).glob("*.sql"))
        
        # Calculate global config hash to detect logic changes
        ctx = self.session.get_agent_context()
        config_hash = self.manifest.calculate_config_hash("skills", ctx["required_skills"])
        
        pending_files = [f for f in all_files if self.manifest.is_stale(f, config_hash)]
        
        logger.info(f"Migration started. Total: {len(all_files)}, Pending/Stale: {len(pending_files)}")
        
        tasks = [self.process_file_task(f, config_hash) for f in pending_files]
        await asyncio.gather(*tasks)
        logger.info("Migration batch completed.")

    async def process_file_task(self, file_path, config_hash):
        async with self.semaphore:
            try:
                logger.info(f"Processing: {file_path.name}")
                await self.session.process_file_async(file_path)
                self.manifest.mark_done(file_path, config_hash)
            except Exception as e:
                logger.error(f"Failed {file_path.name}: {str(e)}")
                self.manifest.mark_failed(file_path, str(e))
