"""Configuration management."""

import os
from dotenv import load_dotenv


class Config:
    """Application configuration."""
    
    def __init__(self):
        load_dotenv()
        
        # AI Service Configuration
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
        self.gemini_api_key = os.getenv('GEMINI_API_KEY')
        self.ai_provider = os.getenv('AI_PROVIDER', 'gemini')
        
        # Model Configuration
        self.openai_model = os.getenv('OPENAI_MODEL', 'gpt-4')
        self.anthropic_model = os.getenv('ANTHROPIC_MODEL', 'claude-3-sonnet-20240229')
        self.gemini_model = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
        
        # Logging
        self.log_level = os.getenv('LOG_LEVEL', 'INFO')
    
    def validate(self) -> bool:
        """Validate required configuration."""
        if self.ai_provider == 'openai' and not self.openai_api_key:
            raise ValueError("OPENAI_API_KEY is required when using OpenAI provider")
        
        if self.ai_provider == 'anthropic' and not self.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY is required when using Anthropic provider")
        
        if self.ai_provider == 'gemini' and not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is required when using Gemini provider")
        
        return True