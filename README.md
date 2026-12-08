# MindCalm AI — Machine Learning I

An educational binary classification project for lower versus higher recorded anxiety scores.

## Local setup

1. Extract `enhanced_anxiety_dataset.csv` from the uploaded ZIP and put it in the same folder as `MindCalm.ipynb`.
2. Install the dependencies: `python -m pip install -r requirements.txt`.
3. Open the notebook in VS Code, select your Python environment, and run all cells in order.

The CSV is not uploaded; use your local copy. No GitHub Actions are configured. The notebook uses a relative filename, not an absolute path.

## Workflow

EDA, cleaning, training-only mutual information feature selection, Top 10 versus 12 features, simple stress/sleep/caffeine interactions, Logistic Regression, KNN, Decision Tree, Random Forest and Gradient Boosting. The best model is selected by validation accuracy before test evaluation. Accuracy, macro precision, recall, F1, ROC-AUC and confusion matrices are computed from the held-out test set.

## Output files

- cleaned_anxiety.csv
- feature_importance.csv
- feature_comparison.csv
- validation_results.csv
- test_results.csv
- best_model.pkl — fitted preprocessing and model
- model_metadata.json — selected features, input ranges, categories, model and scikit-learn version

For deployment, use `predict.py` as a minimal example. Use the same package versions as training. Only load a trusted pickle file.

## Source and limitations

[Social Anxiety Dataset on Kaggle](https://www.kaggle.com/datasets/natezhang123/social-anxiety-dataset). Data provenance and clinical validity are not established. Scores 1–4 are Lower; 5–10 are Higher. This is a project-defined classification, not a medical diagnosis or future prediction. The same dataset has been explored in preliminary experiments; the local test result is internal, not independent validation. Do not publish personal responses.
