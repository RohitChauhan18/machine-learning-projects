# Machine learning and language processing

Three projects from my work at IIT Guwahati. Each directory contains its own data or experiment files.

| Project | Starting point | What to look for |
| --- | --- | --- |
| Banknote classification | [Notebook](Banknote-classification/main.ipynb) | Follow the classifier from the [input features](Banknote-classification/data_banknote_authentication.txt) to its predictions. |
| English to Japanese dictionary | [Project guide](English_To_Japanese_Dictionary/mt-assignment-final-master/README.md) | Compare the CSV and Excel outputs before running the data collection scripts. |
| Article bias prediction | [Experiment notebooks](Multi-Approach-Similarity-Based-Article-Bias-Prediction-using-LSTM/) | Compare LSTM experiments using co-matching, entailment and attention. |

## Running the dictionary project

From the repository root, create an isolated Python environment and run the following commands.

```sh
cd English_To_Japanese_Dictionary/mt-assignment-final-master
python -m pip install -r requirements.txt
python -m pip check
```

The scripts contact an external dictionary site. Use the included exports for offline exploration. The requirements above cover the dictionary only.
