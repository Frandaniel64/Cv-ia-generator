"""
List available Gemini models
"""
import google.generativeai as genai
import os

api_key = os.environ.get("GEMINI_API_KEY")
print(f"Checking models for API Key: {api_key[:5]}...")

if not api_key:
    print("❌ No GEMINI_API_KEY found in environment variables")
    exit(1)

genai.configure(api_key=api_key)

try:
    print("\nAvailable Models:")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"❌ Error listing models: {e}")
