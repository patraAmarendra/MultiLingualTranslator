import requests
import json

def test_multiline_api():
    """Test multi-line translation via API"""
    
    # API endpoint
    base_url = "http://localhost:8000"
    
    # Test multi-line text
    multiline_text = """Hello and welcome to India.

This is a beautiful country with rich culture.
We have many different languages.

Thank you for visiting us.
Have a wonderful stay!"""

    print("Testing Multi-line Translation API")
    print("=" * 50)
    print("Input text:")
    print(f'"""{multiline_text}"""')
    print()

    # Test Hindi translation
    print("🇮🇳 Testing Hindi Translation:")
    try:
        response = requests.post(
            f"{base_url}/translate/hindi",
            json={"text": multiline_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print("Hindi Result:")
            print(f'"""{result["hindi"]}"""')
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

    print("\n" + "-" * 50)

    # Test Odia translation
    print("🇮🇳 Testing Odia Translation:")
    try:
        response = requests.post(
            f"{base_url}/translate/odia",
            json={"text": multiline_text},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print("Odia Result:")
            print(f'"""{result["odia"]}"""')
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    test_multiline_api()
