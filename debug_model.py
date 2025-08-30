from transformers import MarianTokenizer, MarianMTModel

# Load the model
model_path = "./models/fine_tuned_model"
tokenizer = MarianTokenizer.from_pretrained(model_path)
model = MarianMTModel.from_pretrained(model_path)

print("Model loaded successfully")
print(f"Vocab size: {tokenizer.vocab_size}")
print(f"Model config: {model.config}")

# Test basic generation
test_inputs = [
    ">>ori<< Hello",
    ">>hin<< Hello", 
    ">>ori<< India should be a global leader in technology.",
    "Hello world"
]

for test_input in test_inputs:
    print(f"\n=== Testing: {test_input} ===")
    try:
        inputs = tokenizer([test_input], return_tensors="pt", padding=True, truncation=True, max_length=128)
        print(f"Input IDs: {inputs['input_ids']}")
        print(f"Input shape: {inputs['input_ids'].shape}")
        
        # Try different generation strategies
        outputs = model.generate(
            inputs['input_ids'],
            attention_mask=inputs['attention_mask'],
            max_length=50,
            min_length=1,
            num_beams=1,  # Greedy decoding
            do_sample=False,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id
        )
        
        print(f"Output shape: {outputs.shape}")
        print(f"Output IDs: {outputs}")
        
        decoded = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"Decoded: '{decoded}'")
        
        # Try decoding just the generated part
        generated_part = outputs[0][inputs['input_ids'].shape[1]:]
        if len(generated_part) > 0:
            decoded_generated = tokenizer.decode(generated_part, skip_special_tokens=True)
            print(f"Generated part only: '{decoded_generated}'")
        else:
            print("No new tokens generated")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
