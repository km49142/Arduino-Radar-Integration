import pandas as pd
import glob
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# 1. Load all CSVs in the datasets folder
path = 'datasets/*.csv'
all_files = glob.glob(path)
li = [pd.read_csv(f) for f in all_files]
df = pd.concat(li, axis=0, ignore_index=True)

# 2. Prepare Data (Features = Angle & Distance)
X = df[['angle', 'distance']]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 3. Train the Model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# 4. Test Accuracy
predictions = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")

# 5. Save the 'Brain'
joblib.dump(model, 'radar_brain.pkl')
print("Model saved as radar_brain.pkl")