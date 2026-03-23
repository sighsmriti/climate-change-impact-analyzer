from sklearn.linear_model import LinearRegression
import numpy as np

def train_model(df, country):

    country_df = df[df["Country"] == country]

    yearly = country_df.groupby("year")["AverageTemperature"].mean().reset_index()

    X = yearly["year"].values.reshape(-1,1)
    y = yearly["AverageTemperature"].values

    model = LinearRegression()
    model.fit(X,y)

    return model, yearly

def predict_temperature(model, year):

    prediction = model.predict([[year]])

    return float(prediction[0])