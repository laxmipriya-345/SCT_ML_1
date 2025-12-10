# ===========================================
# 🏠 House Price Prediction using Linear Regression
# ===========================================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score
# Step 1: Load Dataset
df = pd.read_csv("/content/Housing.csv")

print("✅ Dataset Loaded Successfully!")
print(df.head(), "\n")
# Step 2: Define Features and Target
X = df.drop(columns=['price'])
y = df['price']
# Step 3: Separate Categorical and Numerical Columns
categorical_cols = ['mainroad', 'guestroom', 'basement',
                    'hotwaterheating', 'airconditioning',
                    'prefarea', 'furnishingstatus']

numerical_cols = ['area', 'bedrooms', 'bathrooms', 'stories', 'parking']
# Step 4: Preprocessing - Encode Categorical Columns
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(drop='first'), categorical_cols)
    ],
    remainder='passthrough'  # keep numerical columns as they are
)
# Step 5: Create Pipeline (Preprocessing + Model)
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])
# Step 6: Split Data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# Step 7: Train the Model
model.fit(X_train, y_train)
# Step 8: Evaluate the Model
y_pred = model.predict(X_test)

print("📊 Model Evaluation:")
print(f"Mean Squared Error (MSE): {mean_squared_error(y_test, y_pred):.2f}")
print(f"R² Score: {r2_score(y_test, y_pred):.2f}")
# Step 9: Example Prediction
# Example: A house with given features
new_house = pd.DataFrame({
    'area': [2500],
    'bedrooms': [4],
    'bathrooms': [3],
    'stories': [2],
    'mainroad': ['yes'],
    'guestroom': ['no'],
    'basement': ['yes'],
    'hotwaterheating': ['no'],
    'airconditioning': ['yes'],
    'parking': [2],
    'prefarea': ['yes'],
    'furnishingstatus': ['furnished']
})

predicted_price = model.predict(new_house)
print(f"\n💰 Predicted price for new house: ${predicted_price[0]:,.2f}")
