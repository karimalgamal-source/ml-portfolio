# Machine learning and data analysis

Four Python projects, including an interactive Streamlit app. The notebooks include charts and test results.

## Heart Failure: Survival Quest

[Play the browser demo](https://karimalgamal-source.github.io/#quest) · [Streamlit UI](app.py) · [Model code](quest_model.py) · [Evaluation notebook](heart-failure-outcomes.ipynb)

I built an arcade interface in Streamlit with three panels for player stats, lab values and health settings. Start a round to see an animated result card. Sound is optional. The local app runs XGBoost when you press Start. The browser version uses scores calculated in advance for 5,112 combinations of fictional profiles and settings. It does not send any inputs to a server.

The original prototype included follow-up duration, which is unknown at the start. This edition removes that field. The score always corresponds to the displayed class. It is a model output for an educational game, not an estimate of personal medical risk.

## Projects

| Notebook | Approach | Result |
| --- | --- | --- |
| [FIFA 19 player value](fifa-player-value.ipynb) | Target encoding and second-degree polynomial regression | R² of 0.892 on 3,582 held-out players. The target is the in-game value. |
| [Survival Quest](app.py) | Streamlit and XGBoost with a stratified 80/20 split | The classifier identified 8 of 19 deaths in the test set. I excluded follow-up duration to avoid using information unavailable at baseline. |
| [Bank customer churn](bank-churn.ipynb) | Class-weighted logistic regression | The model flagged 276 of 393 customers who left. Recall was 70% and precision was 38%. |
| [Café sales](cafe-sales.ipynb) | Pandas data cleaning and revenue analysis | Coffee appeared in the most transactions. Salad generated the most revenue across the 9,064 retained transactions. |

The heart failure notebook is an educational analysis of observed outcomes among patients who already had heart failure. Follow-up periods vary, and the sample is small. It has no clinical application.

## Run locally

I used Python 3.12. From the repository root, run the following commands in a virtual environment.

~~~bash
python -m pip install -r requirements.txt
jupyter lab
~~~

For the game, download the UCI CSV listed below and place it in the data folder. Run the following command from the repository root.

~~~bash
python -m streamlit run app.py
~~~

The app trains once per session without loading external pickle files. The generator in quest_model.py returns the confusion matrix and a list of scores in units of 0.01 percentage points. Iterate in order over player, lab pack, three binary flags (blood pressure, diabetes, anaemia) and ejection fraction from 10 through 80. Results can vary with the XGBoost build and CPU thread count.

Keep input files in a folder named `data` in the repository root. The notebooks also recognize a sibling data folder. Each notebook runs independently. Raw datasets and model files are excluded.

| File | Input |
| --- | --- |
| fifa19.csv | Course extract of FIFA 19 with 17,955 rows, numeric Value and 40 player attributes including Name, Age, Nationality, Club and Position. |
| heart_failure_clinical_records_dataset.csv | [UCI Heart Failure Clinical Records](https://doi.org/10.24432/C5Z89R), 2020, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Download and unzip the CSV. |
| Churn_Modelling.csv | Course extract with 10,000 customers and the Exited label. Columns include RowNumber, CustomerId, Surname, CreditScore, Geography, Gender, Age, Tenure, NumOfProducts, HasCrCard, IsActiveMember and EstimatedSalary. |
| dirty_cafe_sales.csv | 10,000 transactions with Transaction ID, Item, Quantity, Price Per Unit, Total Spent, Payment Method, Location and Transaction Date. |

Exact results depend on the input files and row order. The course extracts are not included.
