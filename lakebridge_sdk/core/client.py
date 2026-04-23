from .auth import AuthContext
from .session import TranspilationSession
from ..dialects.mssql import MSSQLDialect

class DialectFactory:
    """Registry for discovering source dialects."""
    _dialects = {
        "mssql": MSSQLDialect
    }

    @classmethod
    def get(cls, name):
        dialect_cls = cls._dialects.get(name.lower())
        if not dialect_cls:
            raise ValueError(f"Unsupported dialect: {name}")
        return dialect_cls()

class LakebridgeClient:
    """Entry point for the Lakebridge SDK V2."""
    
    def __init__(self, profile=None, host=None, token=None):
        self.auth = AuthContext(profile=profile, host=host, token=token)
        
    def new_session(self, dialect_name, target="databricks", output_root="migration_output"):
        dialect = DialectFactory.get(dialect_name)
        return TranspilationSession(
            auth_context=self.auth,
            dialect=dialect,
            target=target,
            output_root=output_root
        )
