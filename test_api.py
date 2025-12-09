#!/usr/bin/env python3
"""
Simple test script for the Fantasy Text Generator API
"""

import requests
import json
import time

def test_api():
    base_url = "http://localhost:8000"

    print("🧪 Testing Fantasy Text Generator API...")
    print("=" * 50)

    # Test 1: Root endpoint
    print("1. Testing root endpoint...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("✅ Root endpoint working")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")

    # Test 2: Generate name endpoint
    print("\n2. Testing /generate/name endpoint...")
    try:
        response = requests.get(f"{base_url}/generate/name?temperature=0.7&seed=42")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Name generation working: {data.get('name', 'N/A')}")
        else:
            print(f"❌ Name generation failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Name generation error: {e}")

    # Test 3: Generate quest endpoint
    print("\n3. Testing /generate/quest endpoint...")
    try:
        response = requests.get(f"{base_url}/generate/quest?temperature=0.8&seed=123")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Quest generation working: {data.get('quest', 'N/A')[:50]}...")
        else:
            print(f"❌ Quest generation failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Quest generation error: {e}")

    # Test 4: Custom generation endpoint
    print("\n4. Testing /generate POST endpoint...")
    try:
        payload = {
            "prompt": "A magical sword called ",
            "temperature": 0.7,
            "top_k": 50,
            "top_p": 0.95,
            "seed": 42,
            "max_length": 30
        }
        response = requests.post(f"{base_url}/generate", json=payload)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Custom generation working: {data.get('generated_text', 'N/A')}")
        else:
            print(f"❌ Custom generation failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Custom generation error: {e}")

    # Test 5: Story generation endpoint
    print("\n5. Testing /generate/story endpoint...")
    try:
        response = requests.get(f"{base_url}/generate/story?seed=999")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Story generation working: {len(data.get('full_story', ''))} characters")
        else:
            print(f"❌ Story generation failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Story generation error: {e}")

    print("\n" + "=" * 50)
    print("🎮 API testing complete!")
    print("📱 Web UI should be available at: http://localhost:8000")
    print("📚 API docs at: http://localhost:8000/docs")

if __name__ == "__main__":
    test_api()
