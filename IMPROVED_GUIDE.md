# Improved LifeScore

Use `ESS11e04_2.zip` (original complete survey download) or extracted `ESS11e04_2.csv` in the root. The previous 11-column CSV does not contain the new features. Run LifeScore_Improved.ipynb locally. Default binary target: High (8–10), Not High (0–7); set binary=False for original 3 classes. The notebook creates cleaned CSV, metrics, and improved_best_model.pkl. Model choice uses validation macro F1. No scores guaranteed; preliminary feature exploration on the same ESS survey is not independent validation.

## Input codes
- Age: years (15–120)
- Financial_Condition: 1 comfortable, 2 coping, 3 difficult, 4 very difficult
- General_Health: 1 very good, 2 good, 3 fair, 4 bad, 5 very bad
- Social_Meetings: 1 never, 2 less than monthly, 3 monthly, 4 several times monthly, 5 weekly, 6 several times weekly, 7 daily
- Close_Confidants: 0 none, 1 one, 2 two, 3 three, 4 four to six, 5 seven to nine, 6 ten or more
- Social_Participation: 1 much less than peers to 5 much more
- Personal_Safety: 1 very safe, 2 safe, 3 unsafe, 4 very unsafe
- Social_Trust: 0 can't be too careful, 10 most people can be trusted
- Control_Over_Life: 0 no control, 10 complete control
- Marital_Status: original ESS codes 1–6 (see original codebook and INPUT_GUIDE.md)

This estimates current reported happiness. Not future prediction, not validated for Bangladesh.
