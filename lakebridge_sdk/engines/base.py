from abc import ABC, abstractmethod

class BaseLLMEngine(ABC):
    @abstractmethod
    async def generate(self, prompt, system_prompt, tools=None):
        pass
