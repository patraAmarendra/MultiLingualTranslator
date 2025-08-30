import pandas as pd
from datasets import Dataset, DatasetDict

def load_translation_datasets():
    en_od = pd.read_csv("data/english_odia_dataset.csv")
    hi_od = pd.read_csv("data/hindi_odia_dataset.csv")
    code_mixed = pd.read_csv("data/code_mixed_dataset.csv")

    df = pd.concat([en_od, hi_od, code_mixed], ignore_index=True)
    dataset = Dataset.from_pandas(df)
    dataset = dataset.train_test_split(test_size=0.1, seed=42)

    return DatasetDict({
        "train": dataset["train"],
        "test": dataset["test"]
    })

if __name__ == "__main__":
    ds = load_translation_datasets()
    print(ds)
    print(ds["train"][0])
