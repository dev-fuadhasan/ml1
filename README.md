# Relationship Breakup Prediction

Machine Learning I academic project. Predict whether a relationship observed in 2017 continued or ended through breakup/divorce by the 2020 follow-up.

## Run locally

1. Place `HCMST_2017_2022.csv` in the repository root alongside the notebook. Use the converted CSV supplied in the chat (3,510 rows, 725 columns). Alternatively obtain SPSS public version 2.2 from [Stanford HCMST](https://data.stanford.edu/hcmst2017), convert with pandas and pyreadstat using `pd.read_spss("HCMST 2017 to 2022 small public version 2.2.sav", convert_categoricals=False).to_csv("HCMST_2017_2022.csv", index=False)`.
2. Install dependencies: `python -m pip install -r requirements.txt`.
3. Start `jupyter lab`, open `Relationship_Prediction.ipynb` and run all cells.

The raw dataset has not been committed; add your local CSV before running.

## Notebook

- EDA, cohort definition, cleaning, train/validation/test split.
- Ten raw baseline features selected using training-only mutual information.
- Logistic Regression, KNN, Decision Tree, Random Forest and SVM.
- Accuracy, balanced accuracy, precision, recall, F1, ROC-AUC, average precision, confusion matrices and calibration evaluation.
- Best model chosen on validation average precision; final test evaluation and calibrated model export.

## Generated files

- cleaned_candidates.csv
- selected_features.csv
- validation_model_comparison.csv
- best_model_test_metrics.csv
- best_model.pkl (includes preprocessing and calibrated classifier)
- model_metadata.json (website input fields, category labels and package versions)

No training has been executed and no model scores are claimed yet.

## Data source and limitations

HCMST 2017–2022 public version 2.2, Stanford University. See the [official source, citation and data use agreement](https://data.stanford.edu/hcmst2017). Do not identify respondents, charge for redistributed data, or omit the citation; inform the dataset contact about work using the data. This US observational survey is subject to follow-up attrition and is not a validated personal prediction tool. Use the model for educational demonstration only.
