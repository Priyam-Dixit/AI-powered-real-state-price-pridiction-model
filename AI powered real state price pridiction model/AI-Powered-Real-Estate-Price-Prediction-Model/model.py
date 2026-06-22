import numpy as np
from sklearn.linear_model import LinearRegression

def train_model():
    """Train a linear regression model for house price prediction"""
    X = np.array([
        [1000, 2, 1, 10],
        [1500, 3, 2, 8],
        [2000, 3, 2, 6],
        [2500, 4, 3, 5],
        [3000, 4, 3, 4]
    ])
    
    y = np.array([200000, 300000, 400000, 500000, 600000])
    
    model = LinearRegression()
    model.fit(X, y)
    
    return model

def predict_price(model, area, bedrooms, bathrooms, age):
    """Predict house price based on features"""
    features = np.array([[area, bedrooms, bathrooms, age]])
    prediction = model.predict(features)
    return int(prediction[0])
