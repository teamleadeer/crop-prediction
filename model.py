import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("crop_data.csv")

# Features (Input)
X = data[["Rainfall", "Temperature", "Fertilizer"]]

# Target (Output)
y = data["Yield"]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Prediction function
def predict_crop(rainfall, temperature, fertilizer):
    prediction = model.predict([[rainfall, temperature, fertilizer]])
    return round(prediction[0], 2)
