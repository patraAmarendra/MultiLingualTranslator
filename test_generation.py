from transformers import MarianTokenizer, MarianMTModel

# Test with the original base model first
print("=== Testing Base Model ===")
base_model_name = "Helsinki-NLP/opus-mt-mul-en"
try:
    base_tokenizer = MarianTokenizer.from_pretrained(base_model_name)
    base_model = MarianMTModel.from_pretrained(base_model_name)
    
    # Test base model translation
    test_text = ">>hin<< Hello world"
    inputs = base_tokenizer([test_text], return_tensors="pt", padding=True)
    outputs = base_model.generate(**inputs, max_length=50, num_beams=4)
    result = base_tokenizer.decode(outputs[0], skip_special_tokens=True)
    print(f"Base model result: '{result}'")
    
except Exception as e:
    print(f"Base model error: {e}")

print("\n=== Testing Fine-tuned Model ===")
# Test with our fine-tuned model
model_path = "./models/fine_tuned_model"
tokenizer = MarianTokenizer.from_pretrained(model_path)
model = MarianMTModel.from_pretrained(model_path)

print(f"Fine-tuned tokenizer vocab size: {tokenizer.vocab_size}")
print(f"Fine-tuned model config decoder_start_token_id: {model.config.decoder_start_token_id}")
print(f"Fine-tuned model config eos_token_id: {model.config.eos_token_id}")
print(f"Fine-tuned model config pad_token_id: {model.config.pad_token_id}")

# Test simple generation
test_texts = [
    ">>ori<< Hello",
    ">>hin<< Hello", 
    "Hello world",  # No language prefix
]

for test_text in test_texts:
    print(f"\n--- Testing: '{test_text}' ---")
    try:
        inputs = tokenizer([test_text], return_tensors="pt", padding=True, truncation=True)
        print(f"Input tokens: {tokenizer.convert_ids_to_tokens(inputs['input_ids'][0])}")
        
        # Force decoder start token
        outputs = model.generate(
            **inputs,
            max_length=50,
            min_length=5,
            num_beams=1,  # Greedy
            do_sample=False,
            decoder_start_token_id=model.config.decoder_start_token_id,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
            early_stopping=True
        )
        
        print(f"Output tokens: {tokenizer.convert_ids_to_tokens(outputs[0])}")
        result = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"Result: '{result}'")
        
        # Also try without skip_special_tokens
        result_with_special = tokenizer.decode(outputs[0], skip_special_tokens=False)
        print(f"Result with special tokens: '{result_with_special}'")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
