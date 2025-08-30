import pandas as pd

# Load all datasets
en_od = pd.read_csv("data/english_odia_dataset.csv")
hi_od = pd.read_csv("data/hindi_odia_dataset.csv") 
code_mixed = pd.read_csv("data/code_mixed_dataset.csv")

print("=== Dataset Statistics ===")
print(f"English-Odia entries: {len(en_od)}")
print(f"Hindi-Odia entries: {len(hi_od)}")
print(f"Code-mixed entries: {len(code_mixed)}")
total = len(en_od) + len(hi_od) + len(code_mixed)
print(f"Total entries: {total}")

# Calculate train/test split (90/10)
train_size = int(total * 0.9)
test_size = total - train_size
print(f"Train entries: {train_size}")
print(f"Test entries: {test_size}")
