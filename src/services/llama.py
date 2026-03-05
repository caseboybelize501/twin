import requests
import json
from typing import Dict, Any

class LlamaService:
    def __init__(self, base_url="http://llama:8000"):
        self.base_url = base_url
        
    def generate(self, prompt: str, max_tokens: int = 1024, temperature: float = 0.4) -> str:
        try:
            response = requests.post(
                f"{self.base_url}/generate",
                json={
                    "prompt": prompt,
                    "max_tokens": max_tokens,
                    "temperature": temperature
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("text", "")
            else:
                return f"Error: {response.status_code}"
        except Exception as e:
            return f"Error generating text: {str(e)}"
    
    def generate_json(self, prompt: str, max_tokens: int = 1024, temperature: float = 0.4) -> Dict[str, Any]:
        try:
            response = requests.post(
                f"{self.base_url}/generate",
                json={
                    "prompt": prompt,
                    "max_tokens": max_tokens,
                    "temperature": temperature
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                text = result.get("text", "")
                
                # Try to parse as JSON
                try:
                    return json.loads(text)
                except json.JSONDecodeError:
                    return {"error": "Failed to parse JSON from LLaMA response", "raw_text": text}
            else:
                return {"error": f"HTTP Error: {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}