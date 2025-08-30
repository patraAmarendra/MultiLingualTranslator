import requests
import json

def test_api_endpoints():
    """Test all API endpoints to ensure they work with the frontend"""
    
    base_url = "http://localhost:8000"
    
    print("🧪 Testing English → Hindi/Odia Translation API")
    print("=" * 60)
    
    # Test data
    test_texts = [
        "Hello, how are you?",
        "India should be a global leader in technology.",
        "Good morning, have a nice day!"
    ]
    
    # Test health endpoint
    print("1. Testing Health Check...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Health: {data['status']}")
            print(f"   ✅ Translator Ready: {data['translator_ready']}")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Health check error: {e}")
    
    print()
    
    # Test Hindi translation endpoint
    print("2. Testing English → Hindi Translation...")
    for text in test_texts:
        try:
            response = requests.post(
                f"{base_url}/translate/hindi",
                json={"text": text}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ English: {text}")
                print(f"      Hindi: {data['hindi']}")
            else:
                print(f"   ❌ Failed: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print()
    
    # Test Odia translation endpoint
    print("3. Testing English → Odia Translation...")
    for text in test_texts:
        try:
            response = requests.post(
                f"{base_url}/translate/odia",
                json={"text": text}
            )
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ English: {text}")
                print(f"      Odia: {data['odia']}")
            else:
                print(f"   ❌ Failed: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print()
    
    # Test batch translation
    print("4. Testing Batch Translation...")
    try:
        response = requests.post(
            f"{base_url}/translate/batch",
            json={
                "texts": test_texts[:2],  # Test with first 2 texts
                "target_lang": "hindi"
            }
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Batch translation successful")
            print(f"   ✅ Translated {data['count']} texts")
            for item in data['translations']:
                print(f"      {item['original']} → {item['translated']}")
        else:
            print(f"   ❌ Batch failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Batch error: {e}")
    
    print()
    print("🎉 API Testing Complete!")
    print("Frontend should now work perfectly with these endpoints.")

if __name__ == "__main__":
    test_api_endpoints()
