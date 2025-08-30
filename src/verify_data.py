import pandas as pd

def verify_training_data():
    """Verify the quality and consistency of training data"""
    
    # Load all datasets
    en_od = pd.read_csv("data/english_odia_dataset.csv")
    hi_od = pd.read_csv("data/hindi_odia_dataset.csv") 
    code_mixed = pd.read_csv("data/code_mixed_dataset.csv")
    
    print("=== Dataset Statistics ===")
    print(f"English-Odia entries: {len(en_od)}")
    print(f"Hindi-Odia entries: {len(hi_od)}")
    print(f"Code-mixed entries: {len(code_mixed)}")
    print(f"Total entries: {len(en_od) + len(hi_od) + len(code_mixed)}")
    print()
    
    # Check for technology-related entries
    print("=== Technology-related entries ===")
    
    # Hindi-Odia technology entries
    hi_tech = hi_od[hi_od['source'].str.contains('तकनी|तकनोलोज़ी|भारत', case=False, na=False)]
    print("Hindi-Odia technology entries:")
    for _, row in hi_tech.iterrows():
        print(f"  {row['source']} -> {row['target']}")
    print()
    
    # English-Odia technology entries  
    en_tech = en_od[en_od['source'].str.contains('technology|India.*leader|global.*leader', case=False, na=False)]
    print("English-Odia technology entries:")
    for _, row in en_tech.iterrows():
        print(f"  {row['source']} -> {row['target']}")
    print()
    
    # Check language pair formats
    print("=== Language Pair Formats ===")
    all_pairs = list(en_od['language_pair'].unique()) + list(hi_od['language_pair'].unique()) + list(code_mixed['language_pair'].unique())
    unique_pairs = set(all_pairs)
    print(f"Unique language pairs: {unique_pairs}")
    print()
    
    # Check for potential issues
    print("=== Potential Issues ===")
    
    # Check for empty entries
    empty_source = len(en_od[en_od['source'].isna()]) + len(hi_od[hi_od['source'].isna()]) + len(code_mixed[code_mixed['source'].isna()])
    empty_target = len(en_od[en_od['target'].isna()]) + len(hi_od[hi_od['target'].isna()]) + len(code_mixed[code_mixed['target'].isna()])
    
    print(f"Empty source entries: {empty_source}")
    print(f"Empty target entries: {empty_target}")
    
    # Check for very short/long entries
    all_data = pd.concat([en_od, hi_od, code_mixed], ignore_index=True)
    short_entries = len(all_data[all_data['source'].str.len() < 5])
    long_entries = len(all_data[all_data['source'].str.len() > 200])
    
    print(f"Very short entries (<5 chars): {short_entries}")
    print(f"Very long entries (>200 chars): {long_entries}")

if __name__ == "__main__":
    verify_training_data()
