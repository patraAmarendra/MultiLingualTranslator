from datasets import DatasetDict
from transformers import (
    MarianTokenizer,
    MarianMTModel,
    DataCollatorForSeq2Seq,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments
)
from load_dataset import load_translation_datasets

# Map language pairs to model-specific codes
LANG_CODE_MAP = {
    "en": "eng",
    "hi": "hin", 
    "od": "ori",
    "or": "ori"  # Standard Odia code
}

# IndicTrans2 language codes (different from Helsinki models)
INDICTRANS_LANG_MAP = {
    "en": "eng_Latn",
    "hi": "hin_Deva",
    "od": "ori_Orya", 
    "or": "ori_Orya"
}

def preprocess_function(examples, tokenizer, model_name=""):
    # Optimized for English → Hindi/Odia translation with multi-line support
    is_indictrans = "indictrans" in model_name.lower()
    
    inputs = []
    for text, lp in zip(examples["source"], examples["language_pair"]):
        # Clean and normalize text for multi-line handling
        if isinstance(text, str):
            # Replace multiple newlines with single space to maintain sentence flow
            text = text.replace('\n', ' ').replace('\r', ' ')
            # Remove extra spaces
            text = ' '.join(text.split())
            # Ensure text is not empty
            if not text.strip():
                text = "Hello"  # fallback text
        else:
            text = str(text) if text else "Hello"
        
        # Handle different language pair formats
        lp_parts = lp.split('-')
        if len(lp_parts) == 2:
            src_lang, target_lang = lp_parts[0], lp_parts[1]
        elif len(lp_parts) == 3:
            src_lang, _, target_lang = lp_parts[0], lp_parts[1], lp_parts[2]  # code-mixed case
        else:
            src_lang, target_lang = "en", "od"  # default
        
        # For English → Hindi/Odia translation
        if is_indictrans:
            # IndicTrans2 format for English to Indic languages
            if target_lang in ["hi", "hin"]:
                target_code = "hin_Deva"  # Hindi in Devanagari script
            elif target_lang in ["od", "or", "ori"]:
                target_code = "ori_Orya"  # Odia in Odia script
            else:
                target_code = "ori_Orya"  # default to Odia
            
            # IndicTrans2 expects: <2target_lang> source_text
            # Ensure proper formatting for multi-line content
            formatted_text = f"<2{target_code.split('_')[0]}> {text.strip()}"
            inputs.append(formatted_text)
        else:
            # Helsinki/Marian format
            if target_lang in ["hi", "hin"]:
                target_code = "hin"
            elif target_lang in ["od", "or", "ori"]:
                target_code = "ori"
            else:
                target_code = "ori"  # default to Odia
            
            formatted_text = f">>{target_code}<< {text.strip()}"
            inputs.append(formatted_text)
    
    # Process targets with same multi-line handling
    processed_targets = []
    for target in examples["target"]:
        if isinstance(target, str):
            # Replace newlines with spaces for targets too
            target = target.replace('\n', ' ').replace('\r', ' ')
            target = ' '.join(target.split())
            if not target.strip():
                target = "नमस्ते"  # fallback Hindi text
        else:
            target = str(target) if target else "नमस्ते"
        processed_targets.append(target.strip())

    # Tokenize inputs and targets with increased max length for multi-line content
    max_len = 512 if is_indictrans else 256  # Increased for multi-line support
    
    model_inputs = tokenizer(
        inputs, 
        max_length=max_len,
        truncation=True, 
        padding=True,
        return_tensors=None,
        add_special_tokens=True  # Ensure special tokens are added
    )
    
    with tokenizer.as_target_tokenizer():
        labels = tokenizer(
            processed_targets, 
            max_length=max_len,
            truncation=True, 
            padding=True,
            return_tensors=None,
            add_special_tokens=True
        )

    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

def main():
    # For English → Hindi and English → Odia translation
    # Best option: Use IndicTrans2 English to Indic model
    model_name = "ai4bharat/indictrans2-en-indic-1B"  # English to Indian languages
    
    # Alternative fallback options:
    # model_name = "Helsinki-NLP/opus-mt-en-mul"        # English to multiple languages
    # model_name = "facebook/mbart-large-50-many-to-many-mmt"  # Multilingual model
    
    print(f"Loading English→Indic model: {model_name}")
    print("This model is optimized for English → Hindi and English → Odia translation")
    
    try:
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name)
        print("IndicTrans2 English→Indic model loaded successfully!")
    except Exception as e:
        print(f"Failed to load IndicTrans2: {e}")
        print("Falling back to Helsinki English→Multilingual model")
        model_name = "Helsinki-NLP/opus-mt-en-mul"
        try:
            tokenizer = MarianTokenizer.from_pretrained(model_name)
            model = MarianMTModel.from_pretrained(model_name)
            print("Helsinki English→Multilingual model loaded!")
        except Exception as e2:
            print(f"Helsinki model also failed: {e2}")
            print("Using English→Hindi as final fallback")
            model_name = "Helsinki-NLP/opus-mt-en-hi"
            tokenizer = MarianTokenizer.from_pretrained(model_name)
            model = MarianMTModel.from_pretrained(model_name)
            print("English→Hindi fallback model loaded!")

    dataset = load_translation_datasets()
    
    # Pass model_name to preprocessing function
    tokenized_dataset = dataset.map(
        lambda x: preprocess_function(x, tokenizer, model_name), 
        batched=True
    )

    data_collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model)

    training_args = Seq2SeqTrainingArguments(
        output_dir="./models/fine_tuned_model",
        eval_strategy="epoch",
        save_strategy="epoch",
        save_total_limit=3,
        learning_rate=3e-5,  # Lower learning rate for large models like IndicTrans2
        per_device_train_batch_size=2,  # Smaller batch size for large models
        per_device_eval_batch_size=2,
        num_train_epochs=3,
        predict_with_generate=True,
        logging_dir="./logs",
        logging_steps=10,
        warmup_steps=500,  # More warmup steps for better training
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        fp16=False,  # Set to True if you have a compatible GPU
        dataloader_pin_memory=False,
        gradient_accumulation_steps=2,  # Simulate larger batch size
        max_grad_norm=1.0  # Gradient clipping for stability
    )

    trainer = Seq2SeqTrainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset["train"],
        eval_dataset=tokenized_dataset["test"],
        tokenizer=tokenizer,
        data_collator=data_collator
    )

    trainer.train()
    trainer.save_model("./models/fine_tuned_model")
    tokenizer.save_pretrained("./models/fine_tuned_model")

if __name__ == "__main__":
    main()
