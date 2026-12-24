"""Mistral AI provider profile.

Mistral AI exposes an OpenAI-compatible chat completions API at
``https://api.mistral.ai/v1`` authenticated with a bearer API key
(``MISTRAL_API_KEY``). Chat, reasoning (Magistral), code (Devstral/Codestral)
and vision (Pixtral) models are all served through the same endpoint.

Note: a Mistral *web subscription* (Le Chat Pro) does NOT grant API access;
this provider therefore uses an API key from console.mistral.ai.
"""

from providers import register_provider
from providers.base import ProviderProfile

_MISTRAL_BASE = "https://api.mistral.ai/v1"
_MISTRAL_MODELS_URL = f"{_MISTRAL_BASE}/models"

class MistralProfile(ProviderProfile):
    """Mistral AI — OpenAI-compatible chat completions API (bearer API key)."""


mistral = MistralProfile(
    name="mistral",
    aliases=("mistral-ai", "le-chat-api"),
    env_vars=("MISTRAL_API_KEY", "MISTRAL_BASE_URL"),
    display_name="Mistral AI",
    description="Mistral AI — Large/Medium/Small, Magistral, Devstral, Pixtral (API key)",
    signup_url="https://console.mistral.ai/",
    base_url=_MISTRAL_BASE,
    models_url=_MISTRAL_MODELS_URL,
    fallback_models=(
        "mistral-large-latest",
        "mistral-medium-latest",
        "mistral-small-latest",
        "magistral-medium-latest",
        "magistral-small-latest",
        "devstral-medium-latest",
        "codestral-latest",
        "pixtral-large-latest",
    ),
    default_aux_model="mistral-small-latest",
)

register_provider(mistral)
