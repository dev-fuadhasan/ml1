# Website input guide

Use a pandas DataFrame with the exact columns and codes below. Load `best_model.pkl` using joblib and call `predict`. Preprocessing is already inside the saved pipeline.

| Feature | Input codes |
|---|---|
| Age | Age in years (ESS respondents 15+) |
| Gender | 1 Male, 2 Female (survey codes) |
| Education_Years | Completed full-time-equivalent years of education |
| Main_Activity | 1 Paid work, 2 Education, 3 Unemployed seeking work, 4 Unemployed not seeking work, 5 Permanently sick/disabled, 6 Retired, 7 Community/military service, 8 Housework/caregiving, 9 Other |
| Financial_Condition | 1 Comfortable, 2 Coping, 3 Difficult, 4 Very difficult |
| Marital_Status | 1 Married, 2 Registered civil union, 3 Legally separated, 4 Divorced/civil union dissolved, 5 Widowed, 6 Never married or registered in civil union |
| General_Health | 1 Very good, 2 Good, 3 Fair, 4 Bad, 5 Very bad |
| Social_Meetings | 1 Never, 2 Less than monthly, 3 Monthly, 4 Several times monthly, 5 Weekly, 6 Several times weekly, 7 Daily |
| Household_Size | People living regularly in the household, including respondent |
| Residential_Area | 1 Big city, 2 Suburbs, 3 Town/small city, 4 Village, 5 Farm/countryside |

Output: Low (0–5), Medium (6–7), High (8–10), based on the original self-reported happiness score. These are project-defined classes, not clinical categories.
