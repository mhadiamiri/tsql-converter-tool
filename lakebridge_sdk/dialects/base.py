from abc import ABC, abstractmethod

class BaseDialect(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

    @property
    def markers(self):
        return ["/*FIXME*/"]

    @abstractmethod
    def required_skills(self, target):
        """Returns skills based on the target platform (databricks/fabric)."""
        pass

    @abstractmethod
    def get_overrides(self):
        pass

    @abstractmethod
    def get_agent_instructions(self, target):
        """Returns target-specific instructions."""
        pass
