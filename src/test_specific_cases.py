from transformers import MarianTokenizer, MarianMTModel

def test_specific_cases():
    """Test specific problematic cases"""
    
    model_path = "./models/fine_tuned_model"
    
    try:
        tokenizer = MarianTokenizer.from_pretrained(model_path)
        model = MarianMTModel.from_pretrained(model_path)
        print("✅ Model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return
    
    # Test cases with expected outputs
    test_cases = [
        {
            "input": "भारत को तकनोलोज़ी में वैश्विक रीडर होना चाहिए।",
            "expected": "ଭାରତ ଟେକ୍ନୋଲୋଜିରେ ବିଶ୍ୱ ଲିଡର ହେବା ଉଚିତ।",
            "context": "formal"
        },
        {
            "input": "भारत को तकनीक में वैश्विक नेता बनना चाहिए।",
            "expected": "ଭାରତ ଟେକ୍ନୋଲୋଜିରେ ବିଶ୍ୱ ନେତା ହେବା ଉଚିତ।",
            "context": "formal"
        },
        {
            "input": "नमस्ते, आप कैसे हैं?",
            "expected": "ନମସ୍କାର, ଆପଣ କେମିତି ଅଛନ୍ତି?",
            "context": "casual"
        }
    ]
    
    print("=" * 80)
    print("TESTING SPECIFIC CASES")
    print("=" * 80)
    
    for i, case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print(f"Input: {case['input']}")
        print(f"Expected: {case['expected']}")
        
        # Format input like in training
        input_text = f">>ori<< {case['input']}"
        print(f"Formatted Input: {input_text}")
        
        inputs = tokenizer([input_text], return_tensors="pt", truncation=True, max_length=128)
        outputs = model.generate(
            **inputs, 
            max_length=128,
            num_beams=5, 
            early_stopping=True,
            do_sample=False,
            pad_token_id=tokenizer.pad_token_id
        )
        
        translation = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"Actual Output: {translation}")
        
        # Simple accuracy check
        if case['expected'].strip() in translation or translation in case['expected']:
            print("✅ PASS")
        else:
            print("❌ FAIL")
        
        print("-" * 40)

if __name__ == "__main__":
    test_specific_cases()
