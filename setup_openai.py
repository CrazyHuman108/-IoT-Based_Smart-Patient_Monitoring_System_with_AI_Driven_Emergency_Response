#!/usr/bin/env python3
"""
OpenAI API Key Setup Script
Run this script to configure your OpenAI API key for the AI-powered doctor system.
"""

import os
import sys

def main():
    print("🤖 AI-Powered Doctor - OpenAI Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('backend'):
        print("❌ Please run this script from the project root directory")
        print("   (The directory containing the 'backend' folder)")
        sys.exit(1)
    
    print("This script will help you set up your OpenAI API key.")
    print()
    print("Steps to get your API key:")
    print("1. Go to https://platform.openai.com/api-keys")
    print("2. Sign in to your OpenAI account")
    print("3. Click 'Create new secret key'")
    print("4. Copy the key (starts with 'sk-')")
    print()
    
    api_key = input("Enter your OpenAI API key: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        sys.exit(1)
    
    if not api_key.startswith('sk-'):
        print("❌ Invalid API key format. API keys should start with 'sk-'")
        sys.exit(1)
    
    # Create .env file
    env_content = f"""# OpenAI Configuration
OPENAI_API_KEY={api_key}

# MQTT Configuration (optional)
MQTT_BROKER=broker.emqx.io
MQTT_PORT=1883
MQTT_USERNAME=
MQTT_PASSWORD=
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ API key saved to .env file!")
    print()
    print("Next steps:")
    print("1. Make sure you have the openai package installed:")
    print("   pip install openai")
    print()
    print("2. Start the backend server:")
    print("   cd backend")
    print("   python backend.py")
    print()
    print("3. The AI features should now work!")
    print()
    print("💡 Note: Keep your API key secure and don't share it publicly.")

if __name__ == "__main__":
    main()
