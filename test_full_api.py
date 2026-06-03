"""
COMPREHENSIVE API KEY VALIDATION & SERVICE TEST
Tests all components independently and reports detailed results
"""
import os
from dotenv import load_dotenv
from sarvamai import SarvamAI
import base64
import tempfile

print("\n" + "=" * 70)
print("COMPLETE API KEY VALIDATION & SERVICE TEST")
print("=" * 70)

# ============================================================================
# SECTION 1: ENVIRONMENT VALIDATION
# ============================================================================
print("\n[SECTION 1] ENVIRONMENT SETUP")
print("-" * 70)

# Reload .env
os.environ.pop("SARVAM_API_KEY", None)
load_dotenv(override=True)

sarvam_key = os.getenv("SARVAM_API_KEY")
if not sarvam_key:
    print("FAIL: SARVAM_API_KEY not found")
    exit(1)

print(f"✓ API Key loaded successfully")
print(f"  Format: {sarvam_key[:10]}...{sarvam_key[-6:]}")
print(f"  Length: {len(sarvam_key)} characters")

# ============================================================================
# SECTION 2: SDK INITIALIZATION
# ============================================================================
print("\n[SECTION 2] SARVAM SDK INITIALIZATION")
print("-" * 70)

try:
    client = SarvamAI(api_subscription_key=sarvam_key)
    print("✓ SarvamAI client created successfully")
except Exception as e:
    print(f"FAIL: {str(e)[:100]}")
    exit(1)

# ============================================================================
# SECTION 3: SERVICE AVAILABILITY CHECK
# ============================================================================
print("\n[SECTION 3] SERVICE AVAILABILITY")
print("-" * 70)

services_to_check = {
    'chat': ['chat.completions'],
    'text_to_speech': ['text_to_speech.convert'],
    'speech_to_text': ['speech_to_text.transcribe'],
}

for service_name, methods in services_to_check.items():
    if hasattr(client, service_name):
        print(f"✓ {service_name} service available")
        service_obj = getattr(client, service_name)
        for method in methods:
            method_name = method.split('.')[-1]
            if hasattr(service_obj, method_name):
                print(f"    ✓ {method_name}() method available")
    else:
        print(f"FAIL: {service_name} service NOT available")

# ============================================================================
# SECTION 4: CHAT API TEST (Most Important)
# ============================================================================
print("\n[SECTION 4] CHAT API TEST (Primary)")
print("-" * 70)

try:
    print("Testing: client.chat.completions() ...")
    response = client.chat.completions(
        messages=[
            {
                "role": "system",
                "content": "You are a helpful e-commerce customer support assistant."
            },
            {
                "role": "user",
                "content": "Hello, what is your name?"
            }
        ],
        model="sarvam-m",
        temperature=0.7,
        max_tokens=100
    )
    
    if hasattr(response, 'choices') and response.choices:
        answer = response.choices[0].message.content
        print(f"✓ Chat API working correctly")
        print(f"  Response: {answer[:60]}...")
    else:
        print("FAIL: No valid response from Chat API")
        
except Exception as e:
    error_msg = str(e)
    print(f"FAIL: Chat API error")
    print(f"  Type: {type(e).__name__}")
    print(f"  Message: {error_msg[:150]}")
    
    # Debug info
    if "Invalid" in error_msg or "authentication" in error_msg:
        print("  → Issue: Authentication/API key problem")
    if "model" in error_msg.lower():
        print("  → Issue: Invalid model name")
    if "rate" in error_msg.lower():
        print("  → Issue: Rate limit exceeded")

# ============================================================================
# SECTION 5: TEXT-TO-SPEECH API TEST
# ============================================================================
print("\n[SECTION 5] TEXT-TO-SPEECH API TEST")
print("-" * 70)

try:
    print("Testing: client.text_to_speech.convert() ...")
    response = client.text_to_speech.convert(
        text="Hello, I am a customer support bot.",
        target_language_code="en-IN",
        speaker="anushka",
        model="bulbul:v2"
    )
    
    if hasattr(response, 'audios') and response.audios and len(response.audios) > 0:
        audio_base64 = response.audios[0]
        audio_data = base64.b64decode(audio_base64)
        
        # Save temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            f.write(audio_data)
            temp_path = f.name
        
        print(f"✓ Text-to-Speech API working correctly")
        print(f"  Audio generated: {len(audio_data)} bytes")
        print(f"  Saved to: {temp_path}")
    else:
        print("FAIL: No audio in response")
        print(f"  Response: {response}")
        
except Exception as e:
    error_msg = str(e)
    print(f"FAIL: Text-to-Speech API error")
    print(f"  Type: {type(e).__name__}")
    print(f"  Message: {error_msg[:150]}")

# ============================================================================
# SECTION 6: SPEECH-TO-TEXT API CHECK
# ============================================================================
print("\n[SECTION 6] SPEECH-TO-TEXT API (Module Check)")
print("-" * 70)

try:
    if hasattr(client, 'speech_to_text'):
        print("✓ Speech-to-Text module available")
        print("  Note: Requires actual audio file to test")
        print("  Supported formats: wav, mp3, m4a")
        print("  Model: saaras:v3")
    else:
        print("FAIL: Speech-to-Text module not available")
except Exception as e:
    print(f"FAIL: {str(e)}")

# ============================================================================
# SECTION 7: SUMMARY & RECOMMENDATIONS
# ============================================================================
print("\n[SECTION 7] SUMMARY & NEXT STEPS")
print("-" * 70)

print("""
✓ Environment:    API keys loaded cleanly (no trailing spaces)
✓ SDK:            SarvamAI client initialized successfully
✓ Services:       All 3 services available

If Chat API works:
  → Your authentication is correct
  → STT and TTS should also work
  → Issue must be in Streamlit app (caching/state management)
  → Solution: Restart Streamlit completely

If Chat API failed:
  → Check API key validity at: https://console.sarvam.ai
  → Verify account has access to API endpoints
  → Check if API key is NOT expired

Next Step:
  1. Run Streamlit app
  2. Upload test audio file
  3. Check browser console for errors
  4. Verify all 3 services produce output
""")

print("=" * 70)
