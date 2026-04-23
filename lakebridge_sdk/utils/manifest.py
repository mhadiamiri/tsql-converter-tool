import sqlite3
import hashlib
from pathlib import Path

class MigrationManifest:
    def __init__(self, db_path="migration_manifest.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS manifest (
                    file_path TEXT PRIMARY KEY,
                    source_hash TEXT,
                    config_hash TEXT,
                    status TEXT,
                    error_message TEXT
                )
            """)

    def _calculate_file_hash(self, file_path):
        return hashlib.md5(Path(file_path).read_bytes()).hexdigest()

    def calculate_config_hash(self, skills_root, required_skills):
        """Generates a hash based on the content of all required skill instructions."""
        combined_content = ""
        skills_path = Path(skills_root)
        for skill_name in sorted(required_skills):
            for skill_file in skills_path.rglob("SKILL.md"):
                if skill_name in skill_file.parent.name:
                    combined_content += skill_file.read_text()
        return hashlib.md5(combined_content.encode()).hexdigest()

    def is_stale(self, file_path, config_hash):
        """Checks if file needs processing based on both source and config hashes."""
        current_source_hash = self._calculate_file_hash(file_path)
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT source_hash, config_hash, status FROM manifest WHERE file_path = ?", 
                (str(file_path),)
            )
            row = cursor.fetchone()
            if not row: return True
            if row[0] != current_source_hash: return True
            if row[1] != config_hash: return True
            if row[2] != "DONE": return True
        return False

    def mark_done(self, file_path, config_hash):
        source_h = self._calculate_file_hash(file_path)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO manifest (file_path, source_hash, config_hash, status)
                VALUES (?, ?, ?, 'DONE')
                ON CONFLICT(file_path) DO UPDATE SET
                    source_hash = excluded.source_hash,
                    config_hash = excluded.config_hash,
                    status = 'DONE',
                    error_message = NULL
            """, (str(file_path), source_h, config_hash))

    def mark_failed(self, file_path, error):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT INTO manifest (file_path, status, error_message)
                VALUES (?, 'FAILED', ?)
                ON CONFLICT(file_path) DO UPDATE SET
                    status = 'FAILED',
                    error_message = excluded.error_message
            """, (str(file_path), error))
