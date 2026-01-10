import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error, r2_score
#splitting the data for models and choosing target feature.
def splitting_data(df, target="median_house_value"):
    X = df.drop(columns=[target, "ocean_proximity"])
    y = df[target]
    return train_test_split(X, y, test_size=0.2, random_state=42)
#training linear reggresion model
def linear_regression_training(x_train, y_train):
    linear_model = LinearRegression()
    linear_model.fit(x_train, y_train)
    return linear_model
#training decision tree regressor model for california dataset
def decision_tree_training(x_train, y_train):
    decision_tree_model = DecisionTreeRegressor(random_state=42)
    decision_tree_model.fit(x_train, y_train)
    return decision_tree_model
#evaluation of the models how did well did they work?
def evaluating_models(model, x_test, y_test):
    y_pred = model.predict(x_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    return mse, r2, y_pred