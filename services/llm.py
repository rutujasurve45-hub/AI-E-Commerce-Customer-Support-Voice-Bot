import os
import re
from dotenv import load_dotenv
from sarvamai import SarvamAI

def get_sarvam_client():
    """Get fresh Sarvam client with reloaded API key."""
    load_dotenv(override=True)  # Force reload from disk
    api_key = os.getenv("SARVAM_API_KEY")
    if not api_key:
        raise ValueError("SARVAM_API_KEY not found in .env")
    return SarvamAI(api_subscription_key=api_key)

SYSTEM_PROMPT = (
    "You are a helpful e-commerce customer support assistant. "
    "Answer politely and concisely. Keep responses brief and to the point, ideally one or two short sentences unless the user asks for more detail. "
    "Do NOT include any analysis, internal reasoning, or tags such as <think> in your response. "
    "Return only the final response text."
)

MODEL_NAME = "sarvam-105b"


def clean_assistant_response(text):
    """Minimal cleaning - just remove obvious thinking tags if present."""
    if not text:
        return ""
    text = re.sub(r"<think>[\s\S]*?</think>", "", text, flags=re.IGNORECASE)
    return text.strip()


def get_llm_response(user_query):
    try:
        client = get_sarvam_client()
        response = client.chat.completions(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query}
            ],
            model=MODEL_NAME,
            temperature=0.7,
            max_tokens=256,
        )

        if hasattr(response, "choices") and response.choices:
            content = response.choices[0].message.content
            if content:
                return clean_assistant_response(content)
            else:
                return "Error: LLM returned empty response. Please try again."

        return "Error: No assistant response returned from Sarvam."
    except Exception as e:
        error_text = str(e)
        if "invalid_api_key_error" in error_text or "Invalid or missing authentication credentials" in error_text:
            return "Error: Invalid SARVAM_API_KEY. Please check your .env file and key permissions."
        return f"Error: {error_text}"

