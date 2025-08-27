# Based on prompt with Github Copilot
import os
import time
from functools import wraps
from crewai import LLM
import litellm

def retry_on_connection_error(max_retries=3, backoff_factor=2, initial_delay=1):
    """Décorateur pour retry automatique sur les erreurs de connexion litellm"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (litellm.exceptions.APIConnectionError, ConnectionError) as e:
                    error_msg = str(e)
                    should_retry = (
                        "Connection refused" in error_msg or 
                        "Server disconnected" in error_msg or
                        "timeout" in error_msg.lower() or
                        "connection reset" in error_msg.lower()
                    )
                    
                    if should_retry and attempt < max_retries - 1:
                        delay = initial_delay * (backoff_factor ** attempt)
                        print(f"[RETRY] Erreur de connexion (tentative {attempt + 1}/{max_retries}), retry dans {delay}s: {error_msg}")
                        time.sleep(delay)
                        continue
                    else:
                        print(f"[ERROR] Échec définitif après {attempt + 1} tentatives: {error_msg}")
                        raise
            return func(*args, **kwargs)
        return wrapper
    return decorator

class ResilientLLM(LLM):
    """LLM avec retry automatique pour les erreurs de connexion"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Wrapper la méthode call avec retry plus agressif
        self.call = retry_on_connection_error(max_retries=5, backoff_factor=2, initial_delay=2)(self.call)

def get_model_provider(preference=None):
    """
    Retourne le provider et les paramètres du modèle selon la config .env et la préférence.
    Args:
        preference (str): 'openai', 'ollama' ou None (auto selon HYBRID_MODE)
    Returns:
        dict: { 'provider': ..., 'model': ..., 'base_url': ..., 'api_key': ... }
    """
    hybrid = os.getenv('HYBRID_MODE', 'false').lower() == 'true'
    print(f"[INFO] Using model provider: {preference}, Hybrid mode: {hybrid}")
    print(f"[INFO] Using OLLAMA base URL: {os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')}")
    if preference == 'openai' or (preference is None and not hybrid):
        return {
            # 'provider': 'openai',
            'model': f"{preference}/{os.getenv('OPENAI_MODEL', 'gpt-4o')}",
            'api_key': os.getenv('OPENAI_API_KEY'),
            'base_url': None
        }
    elif preference == 'ollama2' or (preference is None and hybrid):
        return {
            'provider': os.getenv('OLLAMA_PROVIDER', 'ollama'),
            'model': f"ollama/{os.getenv('OPENAI_MODEL', 'llama3.2')}",
            'base_url': os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434'),
            'api_key': None
        }
    elif preference == 'ollama' or (preference is None and hybrid):
        return {
            'provider': os.getenv('OLLAMA_PROVIDER', 'ollama'),
            'model': f"ollama/{os.getenv('OLLAMA_MODEL', 'llama3.2')}",
            'base_url': os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434'),
            'api_key': None
        }
    else:
        raise ValueError('Provider non reconnu ou configuration hybride invalide.')

def get_resilient_llm(preference=None):
    """
    Retourne une instance de LLM avec retry automatique selon la config .env et la préférence.
    Args:
        preference (str): 'openai', 'ollama' ou None (auto selon HYBRID_MODE)
    Returns:
        ResilientLLM: Instance de LLM avec retry capability
    """
    provider_info = get_model_provider(preference)
    return ResilientLLM(**provider_info)
