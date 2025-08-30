print("Starting simple model test...")

try:
    from transformers import MarianTokenizer, MarianMTModel
    print("Imports successful")
    
    # Load model
    model_path = "./models/fine_tuned_model"
    print(f"Loading model from {model_path}")
    
    tokenizer = MarianTokenizer.from_pretrained(model_path)
    print("Tokenizer loaded")
    
    model = MarianMTModel.from_pretrained(model_path)
    print("Model loaded")
    
    # Simple test
    text = "Hello"
    print(f"Testing with: {text}")
    
    inputs = tokenizer([text], return_tensors="pt")
    print(f"Tokenized input: {inputs}")
    
    print("Generating...")
    outputs = model.generate(inputs['input_ids'], max_length=20, num_beams=1)
    print(f"Generated output: {outputs}")
    
    result = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print(f"Decoded result: {result}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("Test completed")
