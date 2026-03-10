"""
LLM service - handles LLM inference via Ollama
Uses minimax model through Ollama
"""
import os
import asyncio
import aiohttp
from typing import Optional, Dict, Any

# Configuration for Ollama + MiniMax
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_MODEL = os.environ.get("LLM_MODEL", "minimax-m2.5:cloud")

# Fallback responses for when LLM is not available
FALLBACK_RESPONSES = {
    "helpful": "I'm ready to help! I've been trained on your course materials. Feel free to ask me questions about the content.",
    "socratic": "That's an interesting question. Let me ask you this: What have you learned so far that might help you answer this?",
}

async def generate_response(
    prompt: str,
    system_prompt: str = "",
    mode: str = "helpful",
    temperature: float = 0.7,
    max_tokens: int = 1000
) -> str:
    """
    Generate a response using Ollama with minimax model
    """
    # Check if we should use real LLM
    use_llm = os.environ.get("USE_LLM", "false").lower() == "true"

    if not use_llm:
        # Return fallback for demo purposes
        await asyncio.sleep(0.5)
        return FALLBACK_RESPONSES.get(mode, FALLBACK_RESPONSES["helpful"])

    try:
        # Format prompt with system context
        full_prompt = f"{system_prompt}\n\nUser: {prompt}\n\nAssistant:"

        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{OLLAMA_BASE_URL}/api/generate",
                json={
                    "model": LLM_MODEL,
                    "prompt": full_prompt,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                    "stream": False
                },
                timeout=aiohttp.ClientTimeout(total=60)
            ) as resp:
                if resp.status == 200:
                    result = await resp.json()
                    return result.get("response", "").strip()
                else:
                    error_text = await resp.text()
                    print(f"Ollama error: {error_text}")
                    return FALLBACK_RESPONSES.get(mode, "I apologize, but I'm having trouble processing your request right now.")

    except aiohttp.ClientError as e:
        print(f"LLM connection error: {e}")
        return FALLBACK_RESPONSES.get(mode, "I can't connect to the AI service right now. Please try again later.")
    except Exception as e:
        print(f"LLM error: {e}")
        return FALLBACK_RESPONSES.get(mode, "I apologize, but I'm having trouble processing your request right now.")

async def generate_completion(
    prompt: str,
    temperature: float = 0.7,
    max_tokens: int = 500
) -> str:
    """Generate a simple completion without system prompt"""
    return await generate_response(prompt=prompt, mode="helpful", temperature=temperature, max_tokens=max_tokens)

async def check_llm_health() -> Dict[str, Any]:
    """Check if Ollama is available and healthy"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f"{OLLAMA_BASE_URL}/api/tags",
                timeout=aiohttp.ClientTimeout(total=5)
            ) as resp:
                if resp.status == 200:
                    models = await resp.json()
                    return {
                        "available": True,
                        "model": LLM_MODEL,
                        "ollama_url": OLLAMA_BASE_URL,
                        "models": models.get("models", [])
                    }
                return {"available": False, "error": f"Status {resp.status}"}
    except Exception as e:
        return {
            "available": False,
            "error": str(e),
            "message": f"Cannot connect to Ollama at {OLLAMA_BASE_URL}"
        }
