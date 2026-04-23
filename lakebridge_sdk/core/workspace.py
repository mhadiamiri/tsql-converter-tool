from pathlib import Path
import shutil

class WorkspaceManager:
    """Manages the migration directory structure (Local, UC Volumes, etc)."""
    
    def __init__(self, root_dir):
        self.root = Path(root_dir)
        self.raw_dir = self.root / "raw"
        self.final_dir = self.root / "final"
        self._setup_dirs()

    def _init_dir(self, path):
        path.mkdir(parents=True, exist_ok=True)

    def _setup_dirs(self):
        self._init_dir(self.raw_dir)
        self._init_dir(self.final_dir)

    def get_raw_path(self, filename):
        return self.raw_dir / filename

    def get_final_path(self, filename):
        return self.final_dir / filename

    def prepare_for_refinement(self, filename):
        """Moves/Copies raw output to the final folder for the agent to refine."""
        raw = self.get_raw_path(filename)
        final = self.get_final_path(filename)
        shutil.copy(raw, final)
        return final
