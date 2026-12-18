"""Survival Quest. Train the model on the public UCI CSV, without follow-up duration."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix
from xgboost import XGBClassifier

# Each preset is fictional. The first uses the default values from the original interface.
PLAYERS = {"Nova": (60, 1, 0), "Luna": (38, 0, 0), "Orion": (81, 1, 1)}
LABS = {"Amber": (1.1, 136, 263358, 582), "Jade": (0.8, 141, 312000, 147), "Ruby": (2.9, 129, 168000, 960)}


def train():
    name = "heart_failure_clinical_records_dataset.csv"
    here = Path(__file__).resolve().parent
    source = next((p for p in [here / "data" / name, here.parent / "data" / name] if p.is_file()), None)
    if source is None:
        raise FileNotFoundError(f"Download the UCI CSV into data/{name}. See README.md.")
    df = pd.read_csv(source)
    X = df.drop(columns=["DEATH_EVENT", "time"])
    y = df["DEATH_EVENT"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = Pipeline(steps=[
        ("model", XGBClassifier(
            n_estimators=200, max_depth=3, learning_rate=0.05, subsample=0.8,
            colsample_bytree=0.8, random_state=42, eval_metric="logloss", n_jobs=-1
        ))
    ])
    model.fit(X_train, y_train)
    matrix = confusion_matrix(y_test, model.predict(X_test))
    return model, matrix


def sample(player, labs, flags, hp):
    age, sex, smoking = PLAYERS[player]
    creat, sodium, platelets, cpk = LABS[labs]
    return dict(age=age, anaemia=int(bool(flags & 1)), creatinine_phosphokinase=cpk,
                diabetes=int(bool(flags & 2)), ejection_fraction=hp,
                high_blood_pressure=int(bool(flags & 4)), platelets=platelets,
                serum_creatinine=creat, serum_sodium=sodium, sex=sex, smoking=smoking)


def demo_scores():
    model, matrix = train()
    inputs = [sample(p, l, flags, hp) for p in PLAYERS for l in LABS
              for flags in range(8) for hp in range(10, 81)]
    scores = model.predict_proba(pd.DataFrame(inputs))[:, 1]
    return matrix, [round(float(s) * 10000) for s in scores]


if __name__ == "__main__":
    import json
    cm, scores = demo_scores()
    print(json.dumps({"matrix": cm.tolist(), "scores": scores}))

