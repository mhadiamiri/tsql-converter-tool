import os
from agent_framework.anthropic import AnthropicClient

class AnthropicEngine:
    """Provides a MAF-native Anthropic client."""
    
    def __init__(self, model_name=None):
        self.model = model_name or os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20240620")
        self.client = AnthropicClient(
            model=self.model,
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def get_client(self):
        return self.client
