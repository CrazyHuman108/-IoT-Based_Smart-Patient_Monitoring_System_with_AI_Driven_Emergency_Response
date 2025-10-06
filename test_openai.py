#!/usr/bin/env python3
"""
Test OpenAI API Key Configuration
This script tests if your OpenAI API key is working correctly.
"""

import os
import sys

def test_openai_key():
    """Test the OpenAI API key"""
    print("🧪 Testing OpenAI API Key Configuration")
    print("=" * 50)
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv('.env')  # Explicitly load from .env file
        print("✅ Environment variables loaded from .env")
    except ImportError:
        print("⚠️ python-dotenv not installed, using system environment")
    except Exception as e:
        print(f"⚠️ Error loading .env: {e}")
    
    # Get API key
    api_key = os.getenv('OPENAI_API_KEY')
    print(f"Debug: API key = '{api_key}'")
    
    if not api_key or api_key == 'your-openai-api-key-here':
        print("❌ No API key found!")
        print("Please run: python setup_openai.py")
        return False
    
    if api_key == 'demo-key-not-configured':
        print("⚠️ Demo key detected - OpenAI features will work in fallback mode")
        print("To enable full AI features, get a real API key from:")
        print("https://platform.openai.com/api-keys")
        return True
    
    print(f"🔑 API Key found: {api_key[:10]}...")
    
    # Test OpenAI connection
    try:
        import openai
        openai.api_key = api_key
        
        print("🔄 Testing API connection...")
        
        # Make a simple test request
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello, this is a test."}],
            max_tokens=10
        )
        
        print("✅ API connection successful!")
        print(f"Response: {response.choices[0].message.content}")
        return True
        
    except ImportError:
        print("❌ OpenAI package not installed!")
        print("Please run: pip install openai")
        return False
    except Exception as e:
        print(f"❌ API test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_openai_key()
    
    if success:
        print("\n🎉 OpenAI is ready to use!")
        print("You can now start the backend server and use AI features.")
    else:
        print("\n💡 To fix this:")
        print("1. Run: python setup_openai.py")
        print("2. Install: pip install openai")
        print("3. Get API key from: https://platform.openai.com/api-keys")
