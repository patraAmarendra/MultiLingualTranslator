text-translation-project/
│── data/
│ ├── english_odia_dataset.csv
│ ├── hindi_odia_dataset.csv
│ ├── code_mixed_dataset.csv
│
│── models/
│ └── fine_tuned_model/ # will be created after training
│
│── src/
│ ├── load_dataset.py # dataset loader
│ ├── train.py # training script
│ ├── inference.py # inference script
│ ├── app.py # FastAPI server
│
│── frontend/
│ └── index.html # simple frontend for testing
│
│── requirements.txt
│── README.md
