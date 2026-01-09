import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

data = pd.read_csv("weather.csv")

le = LabelEncoder()
for col in data.columns:
    data[col] = le.fit_transform(data[col])

X = data.drop("Play", axis=1)
y = data["Play"]

model = LogisticRegression()
model.fit(X, y)

def predict_play(o, t, h, w):
    result = model.predict([[o, t, h, w]])[0]
    return "Yes" if result == 1 else "No"
