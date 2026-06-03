"""
SAFE DEBUG SCRIPT - Verify .env file configuration
Never prints full API key, only validates format
"""
import os
from pathlib import Path
from dotenv import load_dotenv

print("=" * 60)
print("STEP 1: .ENV FILE VALIDATION")
print("=" * 60)

# Check if .env file exists
env_path = Path(".env")
if not env_path.exists():
    print("❌ ERROR: .env file not found!")
    print(f"   Expected location: {env_path.absolute()}")
    exit(1)
else:
    print(f"✓ .env file found at: {env_path.absolute()}")
    print(f"  File size: {env_path.stat().st_size} bytes")

# Read .env file content (SAFE - checking format only)
print("\n--- .env File Content (Safe Format Check) ---")
with open(".env", "r") as f:
    lines = f.readlines()
    for i, line in enumerate(lines, 1):
        # Don't print actual values, just format
        if line.strip() and not line.startswith("#"):
            key, _ = line.split("=", 1) if "=" in line else (line.strip(), "")
            value_length = len(line.split("=", 1)[1].strip()) if "=" in line else 0
            print(f"  Line {i}: {key}=***{value_length} chars***")
            
            # Check for issues
            if line.startswith(" "):
                print(f"         ⚠️  WARNING: Line starts with space (leading whitespace)")
            if line.rstrip() != line.rstrip("\n"):
                print(f"         ⚠️  WARNING: Line has trailing whitespace")

print("\n" + "=" * 60)
print("STEP 2: ENVIRONMENT VARIABLE LOADING")
print("=" * 60)

# Test 1: Load without override
print("\nTest 2a: load_dotenv() without override...")
os.environ.pop("SARVAM_API_KEY", None)  # Clear first
load_dotenv()
key1 = os.getenv("SARVAM_API_KEY")
print(f"  Result: {'Loaded' if key1 else 'NOT LOADED'}")

# Test 2: Load with override
print("\nTest 2b: load_dotenv(override=True)...")
load_dotenv(override=True)
key2 = os.getenv("SARVAM_API_KEY")
print(f"  Result: {'Loaded' if key2 else 'NOT LOADED'}")

# Test 3: Direct os.getenv
print("\nTest 2c: Direct os.getenv()...")
key3 = os.getenv("SARVAM_API_KEY")
print(f"  Result: {'Loaded' if key3 else 'NOT LOADED'}")

print("\n" + "=" * 60)
print("STEP 3: API KEY FORMAT VALIDATION")
print("=" * 60)

if key2:
    api_key = key2
    print(f"\n✓ API Key loaded successfully")
    print(f"  Length: {len(api_key)} characters")
    print(f"  Prefix: {api_key[:10]}***")
    print(f"  Suffix: ***{api_key[-8:]}")
    
    # Validate format
    print("\n--- Format Checks ---")
    if api_key.startswith("sk_"):
        print("  ✓ Starts with 'sk_' (Sarvam format)")
    else:
        print(f"  ❌ Does NOT start with 'sk_' (starts with '{api_key[:3]}')")
    
    if len(api_key) > 30:
        print(f"  ✓ Length OK ({len(api_key)} chars)")
    else:
        print(f"  ❌ Length too short ({len(api_key)} chars, should be 50+)")
    
    if " " in api_key:
        print("  ❌ Contains spaces (INVALID)")
    else:
        print("  ✓ No spaces found")
    
    if api_key == api_key.strip():
        print("  ✓ No leading/trailing whitespace")
    else:
        print("  ❌ Has leading/trailing whitespace")
        
    # Check for special characters
    import re
    if re.match(r"^sk_[A-Za-z0-9_]+$", api_key):
        print("  ✓ Valid character set")
    else:
        print("  ⚠️  May contain invalid characters")
else:
    print("❌ ERROR: API key not loaded!")
    print("   Cannot validate format")

print("\n" + "=" * 60)
print("STEP 4: SARVAM SDK CLIENT INITIALIZATION TEST")
print("=" * 60)

if key2:
    try:
        print("\nAttempting to create SarvamAI client...")
        from sarvamai import SarvamAI
        
        client = SarvamAI(api_subscription_key=key2)
        print("✓ SarvamAI client created successfully")
        print(f"  Client type: {type(client).__name__}")
        
        # Check available methods
        print("\n  Available services:")
        if hasattr(client, 'chat'):
            print("    ✓ chat")
        if hasattr(client, 'text_to_speech'):
            print("    ✓ text_to_speech")
        if hasattr(client, 'speech_to_text'):
            print("    ✓ speech_to_text")
            
    except ImportError as e:
        print(f"❌ ERROR: Cannot import SarvamAI - {e}")
        print("  Run: pip install sarvamai")
    except Exception as e:
        print(f"❌ ERROR: Client initialization failed")
        print(f"  Error type: {type(e).__name__}")
        print(f"  Error: {str(e)[:200]}")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("""
If all checks passed:
  → API key is valid and loaded correctly
  → Issue may be in Streamlit caching or service-specific problems
  
If checks failed:
  → Check the specific error above
  → Fix the issue and run this script again
""")
