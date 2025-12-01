"""LLM client for AI-powered vulnerability analysis."""

from typing import Dict, Any, Optional
import openai
import anthropic
from utils.config import Config

try:
    import google.generativeai as genai
except ImportError:
    genai = None


class LLMClient:
    """Client for interacting with various LLM providers."""
    
    def __init__(self, provider: str = "openai"):
        self.provider = provider
        self.config = Config()
        
        if provider == "openai":
            self.client = openai.OpenAI(api_key=self.config.openai_api_key)
            self.model = self.config.openai_model
        elif provider == "anthropic":
            self.client = anthropic.Anthropic(api_key=self.config.anthropic_api_key)
            self.model = self.config.anthropic_model
        elif provider == "gemini":
            if genai is None:
                raise ImportError("google-generativeai package required for Gemini")
            genai.configure(api_key=self.config.gemini_api_key)
            self.model = self.config.gemini_model
    
    def analyze_vulnerability(self, prompt: str) -> Dict[str, Any]:
        """Send vulnerability analysis prompt to LLM."""
        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.1
                )
                return {"content": response.choices[0].message.content}
            
            elif self.provider == "anthropic":
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=2000,
                    messages=[{"role": "user", "content": prompt}]
                )
                return {"content": response.content[0].text}
            
            elif self.provider == "gemini":
                model = genai.GenerativeModel(self.model)
                # Add JSON formatting instruction (Avoid emojis or extra text)
                json_prompt = prompt + "\n\nIMPORTANT: Respond ONLY with valid JSON. Do not include any text before or after the JSON object."
                response = model.generate_content(json_prompt)
                return {"content": response.text}
                
        except Exception as e:
            return {"error": str(e)}