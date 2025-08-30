import pandas as pd
import os

def verify_english_to_indic_data():
    """Verify that the dataset is properly formatted for English → Hindi/Odia translation"""
    
    print("=== DATASET VERIFICATION FOR ENGLISH → HINDI/ODIA ===\n")
    
    # Check all dataset files
    data_files = [
        "data/english_odia_dataset.csv",
        "data/hindi_odia_dataset.csv", 
        "data/code_mixed_dataset.csv"
    ]
    
    total_en_hi = 0
    total_en_od = 0
    total_hi_od = 0
    
    for file_path in data_files:
        if os.path.exists(file_path):
            print(f"📁 Checking {file_path}...")
            try:
                df = pd.read_csv(file_path)
                print(f"   Total entries: {len(df)}")
                
                # Analyze language pairs
                if 'language_pair' in df.columns:
                    lang_pairs = df['language_pair'].value_counts()
                    print(f"   Language pairs:")
                    for pair, count in lang_pairs.items():
                        print(f"     {pair}: {count}")
                        
                        # Count specific translation directions
                        if pair in ['en-od', 'en-or']:
                            total_en_od += count
                        elif pair in ['en-hi', 'en-hin']:
                            total_en_hi += count  
                        elif pair in ['hi-od', 'hi-or', 'hin-ori']:
                            total_hi_od += count
                
                # Show sample entries for English → Hindi/Odia
                print(f"   Sample entries:")
                for i, row in df.head(3).iterrows():
                    src = row.get('source', 'N/A')[:50] + "..." if len(str(row.get('source', 'N/A'))) > 50 else row.get('source', 'N/A')
                    tgt = row.get('target', 'N/A')[:50] + "..." if len(str(row.get('target', 'N/A'))) > 50 else row.get('target', 'N/A')
                    lp = row.get('language_pair', 'N/A')
                    print(f"     {lp}: {src} → {tgt}")
                
                print()
                
            except Exception as e:
                print(f"   ❌ Error reading file: {e}\n")
        else:
            print(f"❌ File not found: {file_path}\n")
    
    print("="*60)
    print("📊 SUMMARY FOR ENGLISH → HINDI/ODIA TRAINING:")
    print("="*60)
    print(f"✅ English → Hindi entries: {total_en_hi}")
    print(f"✅ English → Odia entries: {total_en_od}")
    print(f"ℹ️  Hindi → Odia entries: {total_hi_od} (will be used for additional training)")
    
    total_english_source = total_en_hi + total_en_od
    print(f"\n📈 Total English source entries: {total_english_source}")
    
    if total_english_source > 0:
        print(f"✅ You have sufficient data for English → Hindi/Odia training!")
        
        # Recommendations
        print(f"\n💡 RECOMMENDATIONS:")
        if total_en_hi > 100:
            print(f"✅ Good English→Hindi data ({total_en_hi} entries)")
        else:
            print(f"⚠️  Consider adding more English→Hindi data (current: {total_en_hi})")
            
        if total_en_od > 100:
            print(f"✅ Good English→Odia data ({total_en_od} entries)")
        else:
            print(f"⚠️  Consider adding more English→Odia data (current: {total_en_od})")
            
        print(f"\n🚀 Ready to train with IndicTrans2 model!")
        print(f"   Recommended model: ai4bharat/indictrans2-en-indic-1B")
        
    else:
        print(f"❌ No English source data found! Please add English → Hindi/Odia pairs.")
    
    return total_english_source

if __name__ == "__main__":
    verify_english_to_indic_data()
