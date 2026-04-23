from abc import ABC, abstractmethod

class BaseValidator(ABC):
    @abstractmethod
    async def validate(self, sql: str) -> str:
        """Verifies the syntax of the provided SQL for the target platform."""
        pass
